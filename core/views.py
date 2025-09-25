from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import action
from django.core.mail import send_mail  # for email
import threading   # lightweight async
from rest_framework import viewsets, permissions, serializers,generics,status
from django.db import transaction
from .models import User,Event, Booking
from .serializers import SignupSerializer,EventSerializer, BookingSerializer,BookingCreateSerializer
from .permissions import IsAdminOrReadOnly
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
# Create your views here.

def send_confirmation_email(user_email, event_title, seats):
    def _send():
        send_mail(
            subject="Booking Confirmation",
            message=f"Your booking for {event_title} ({seats} seats) is confirmed!",
            from_email="noreply@ticketapp.com",
            recipient_list=[user_email],
            fail_silently=True,
        )
    threading.Thread(target=_send).start()

class SignupView(generics.CreateAPIView):
    serializer_class = SignupSerializer
    permission_classes = [permissions.AllowAny]
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({
            "id": user.id,
            "email": user.email,
            "name": user.name,
            "role": user.role
        }, status=status.HTTP_201_CREATED)

@method_decorator(cache_page(60*5), name='dispatch')
class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAdminOrReadOnly]
class BookingViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "admin":
            return Booking.objects.all()  # admin sees all bookings
        return Booking.objects.filter(user=user)  # normal user sees only own bookings

    # Use different serializers for create vs list/retrieve
    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return BookingCreateSerializer
        return BookingSerializer

    def perform_create(self, serializer):
        user = self.request.user
        event = serializer.validated_data["event"]
        seats_requested = serializer.validated_data["seats_booked"]

        # Concurrency safe booking
        with transaction.atomic():
            event = Event.objects.select_for_update().get(pk=event.pk)

            if event.available_seats < seats_requested:
                raise serializers.ValidationError("Not enough seats available")

            event.available_seats -= seats_requested
            event.save()

            booking = serializer.save(user=user, status="confirmed")

        # Async confirmation email
        send_confirmation_email(user.email, event.title, seats_requested)
        return booking

    # Custom endpoint: GET /bookings/my/ → user's own bookings
    @action(detail=False, methods=["get"], url_path="my")
    def my_bookings(self, request):
        user = request.user
        qs = Booking.objects.filter(user=user)
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)