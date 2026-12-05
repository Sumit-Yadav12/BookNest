# 📚 BookNest – Online Bookstore

BookNest is a Django-based online bookstore website where users can explore books through a simple and user-friendly interface.

🚧 **Project Status: Work in Progress**

## ✨ Features

- User Signup
- User Login and Logout
- User Account Page
- Book listing
- Book images and details
- Responsive frontend design (in progress)

## 🛠️ Tech Stack

- Python
- Django
- HTML5
- CSS3
- JavaScript
- SQLite
- Git & GitHub

## 📸 Screenshots

### Login Page
![Login Page](static/images/login-library.png)

### Signup Page
![Signup Page](static/images/signup-library.png)

## 📂 Project Structure

```text
BookNest/
│
├── booknest/
├── books/
├── media/
│   └── books/
├── static/
│   ├── css/
│   ├── images/
│   └── js/
├── templates/
├── manage.py
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/Sumit-Yadav12/BookNest.git
```

2. Open the project directory:

```bash
cd BookNest
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project root:

```env
DJANGO_SECRET_KEY=your-secret-key
```

6. Run migrations:

```bash
python manage.py migrate
```

7. Start the development server:

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## 👨‍💻 Developer

**Sumit Yadav**

- GitHub: [Sumit-Yadav12](https://github.com/Sumit-Yadav12)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/sumit-yadav-b3ab13290)

---

⭐ More features and improvements are coming soon!
