# Algorithm Contest UB (UBPC)

Official web platform for the **University of Bojnord Programming Contest (UBPC)**, built with Django for the **Computer Science Association of University of Bojnord**. Originally developed in collaboration with members of the association and deployed across three editions of the contest, it is now open-sourced to support future student organizers.

## Features

-   **Live Countdown Timer**: Real-time countdown displaying days, hours, minutes, and seconds until contest start.
-   **Contest Information & Blog**: Dedicated sections for event schedule, venue details, rules & regulations, blog posts, and contact information.
-   **Django Admin Panel**: Built-in administrative interface for managing participants, content, and contest records.
-   **Responsive Persian UI**: Styled with Bootstrap, Font Awesome, jQuery, Owl Carousel, Magnific Popup, and the Vazir font, including a custom 404 error page.

## Screenshots

|       Home & Hero Slider        |      Event Overview & Schedule      |
| :-----------------------------: | :---------------------------------: |
| ![Home Page](screenshots/1.jpg) | ![Event Details](screenshots/2.jpg) |

|         Live Countdown Timer          |
| :-----------------------------------: |
| ![Countdown Timer](screenshots/3.jpg) |

## Tech Stack

-   **Backend**: Python 3.9 / 3.10+, Django
-   **Frontend**: HTML5, CSS3, Bootstrap, jQuery
-   **Database**: SQLite (development) / PostgreSQL or MySQL (recommended for production)

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/mjavadzare/Algorithm-Contest-UB.git
cd Algorithm-Contest-UB
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
# Linux / macOS
source venv/bin/activate
# Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root (never commit this file):

```env
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### 5. Apply migrations and run the server

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Running Tests

```bash
python manage.py test
```

## Deployment Notes (For Future Organizers)

-   **Fork** this repository before customizing it for a new edition.
-   Set `DEBUG=False` and configure `ALLOWED_HOSTS` in production.
-   Run `python manage.py collectstatic` before serving static files.
-   Keep all credentials (`SECRET_KEY`, database passwords, and Gmail App Passwords) in environment variables.

## Acknowledgments

Built with the collaboration and support of the **Computer Science Association of University of Bojnord** members across three editions of the UBPC.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
