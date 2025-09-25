\# Event Ticket Booking System



A Django-based Event Ticket Booking System with JWT authentication, admin and user roles, booking system, and email notifications.



---



\## Features



\- JWT-based authentication (signup, login, token refresh)

\- Admin:

&nbsp; - Create, update, delete, and view events

&nbsp; - View all bookings

\- User:

&nbsp; - View events

&nbsp; - Book tickets

&nbsp; - View own bookings

\- Email confirmation after successful booking

\- Concurrency-safe booking to prevent overbooking

\- Caching (Redis) for frequently accessed endpoints (optional)

\- Containerized with Docker (optional)



---



\## Tech Stack



\- \*\*Backend:\*\* Django, Django REST Framework

\- \*\*Database:\*\* PostgreSQL / MySQL

\- \*\*Authentication:\*\* JWT (SimpleJWT)

\- \*\*Asynchronous tasks:\*\* threading (or Celery/RabbitMQ)

\- \*\*Caching:\*\* Redis

\- \*\*Containerization:\*\* Docker \& Docker Compose

\- \*\*API Testing / Documentation:\*\* Postman / Swagger



---



\## Setup Instructions



\### 1. Clone the repository



```bash

.

## API Endpoints

| Endpoint          | Method           | Description                        |
| ----------------- | ---------------- | ---------------------------------- |
| `/signup/`        | POST             | User signup                        |
| `/login/`         | POST             | User login (JWT token)             |
| `/token/refresh/` | POST             | Refresh JWT token                  |
| `/events/`        | GET              | List all events (user & admin)     |
| `/events/`        | POST             | Create event (admin only)          |
| `/events/<id>/`   | PUT/PATCH/DELETE | Update/Delete event (admin only)   |
| `/bookings/`      | POST             | Book tickets (authenticated users) |
| `/bookings/my/`   | GET              | View user's own bookings           |

## Setup Instructions
...


git clone https://github.com/Manjima-manohar/Event-Ticket-Booking-System.git

cd <repo-name>



