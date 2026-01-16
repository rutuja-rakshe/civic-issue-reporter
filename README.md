# 🏙️ Civic Issue Reporter

A full-stack web application that enables citizens to report civic issues such as potholes, broken streetlights, and garbage problems, and allows authorities to track and resolve them efficiently.

This project demonstrates **end-to-end full-stack development** using **Django REST Framework** for the backend and **React with Tailwind CSS** for the frontend.

---

## 🚀 Key Features

### 👤 Citizen Features
- Report civic issues with title, description, and category
- View all reported issues
- Track issue status (Open / Resolved)

### 🛠️ Admin / Authority Features
- View all reported issues in a dashboard
- Update issue status to mark problems as resolved

---

## 🛠️ Tech Stack

### Frontend
- React.js
- Tailwind CSS
- Axios

### Backend
- Django
- Django REST Framework
- SQLite (development)

### Tools & Platforms
- Git & GitHub (version control)
- Postman (API testing)
- VS Code

---

## 📂 Project Structure

civic-issue-reporter/
│
├── backend/
│ ├── backend/
│ ├── issues/
│ └── manage.py
│
├── frontend/
│ ├── src/
│ │ ├── components/
│ │ │ ├── IssueForm.js
│ │ │ └── IssueList.js
│ │ ├── api.js
│ │ ├── App.js
│ │ └── index.css
│ └── package.json
│
└── README.md


2️⃣ Backend Setup (Django)
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install django djangorestframework django-cors-headers
python manage.py migrate
python manage.py runserver


Backend will run at:

http://127.0.0.1:8000/


3️⃣ Frontend Setup (React)
cd frontend
npm install
npm start


Frontend will run at:

http://localhost:3000

🔌 REST API Endpoints
Method	Endpoint	Description
GET	/api/issues/	Fetch all issues
POST	/api/issues/	Create a new issue
PATCH	/api/issues/{id}/	Update issue status
DELETE	/api/issues/{id}/	Delete an issue (optional)
🧪 API Testing

All APIs were tested using Postman

CRUD operations verified before frontend integration

Django REST Framework browsable API used for validation

🎨 UI Design

Clean, light-themed UI built with Tailwind CSS

Card-based layout for readability

Status-based color indicators:

🟠 Open

🟢 Resolved

Responsive design for different screen sizes

📌 Future Enhancements

User authentication (Citizen / Admin roles)

Image upload for issue reporting

Location-based reporting with maps

Email or push notifications

Deployment to cloud platforms


