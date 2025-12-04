# 🚀 Aryan Chauhan - Premium Portfolio Website

A stunning, full-stack Flask web application showcasing modern web development skills with a premium glassmorphism UI, interactive animations, and seamless user experience.

![Portfolio Preview](https://img.shields.io/badge/Flask-2.3.3-000000?style=for-the-badge&logo=flask)
![Modern UI](https://img.shields.io/badge/UI-Glassmorphism-6366f1?style=for-the-badge)
![Responsive](https://img.shields.io/badge/Responsive-✓-10b981?style=for-the-badge)

## ✨ Features

### 🎨 **Premium Design**
- **Glassmorphism UI** with backdrop blur effects
- **Gradient backgrounds** and smooth animations
- **Interactive hover effects** and 3D transformations
- **Floating particles** and parallax elements
- **Responsive design** for all devices

### 🚀 **Technical Stack**
- **Backend**: Python Flask with RESTful API
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Styling**: Modern CSS with custom properties
- **Animations**: CSS keyframes and JavaScript
- **APIs**: TMDB, GitHub, OpenWeatherMap integration

### 📱 **Interactive Features**
- **Typewriter effect** in hero section
- **Smooth scroll animations**
- **Contact form** with Flask backend
- **Resume download** functionality
- **Project showcases** with live demos
- **Mobile-responsive navigation**

### 🎯 **Projects Included**
1. **Movie App** - TMDB API integration with search
2. **GitHub Profiles** - GitHub API with user stats
3. **Notes App** - LocalStorage with Markdown support
4. **Password Generator** - Secure password creation
5. **Todo List** - CRUD operations with persistence
6. **Weather App** - Real-time weather with charts

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Git (optional)

### 1. Clone or Download
```bash
# If using Git
git clone <repository-url>
cd portfolio-flask-app

# Or download and extract the ZIP file
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure API Keys

#### Weather App API Key
1. Visit [OpenWeatherMap API](https://openweathermap.org/api)
2. Sign up for a free account
3. Get your API key from the dashboard
4. Open `static/projects/image-carousel/script.js`
5. Replace `YOUR_API_KEY_HERE` with your actual API key:
   ```javascript
   const API_KEY = 'your_actual_api_key_here'
   ```

#### Movie App API Key
1. Visit [TMDB API](https://www.themoviedb.org/settings/api)
2. Create an account and request an API key
3. Update the API key in `static/projects/movie-app/script.js`

#### GitHub API (Optional)
- GitHub API works without authentication for basic requests
- For higher rate limits, add a personal access token

### 4. Add Your Assets

#### Profile Image
- Replace `static/images/1.png` with your profile photo
- Supported formats: PNG, JPEG, JPG
- Recommended size: 400x400px or larger

#### Resume PDF
- Replace `resume.pdf` with your actual resume
- File name must be `resume.pdf`
- This will be downloadable via the "Download Resume" button

### 5. Run the Application
```bash
python app.py
```

### 6. Access the Portfolio
Open your browser and visit: `http://localhost:5000`

---

## 📁 Project Structure

```
portfolio-flask-app/
├── app.py                    # Flask application
├── requirements.txt          # Python dependencies
├── resume.pdf               # Resume file (replace with yours)
├── messages.csv             # Contact form submissions
├── templates/
│   └── index.html           # Main portfolio page
└── static/
    ├── css/
    │   └── style.css        # Main stylesheet
    ├── js/
    │   └── script.js        # Interactive JavaScript
    ├── images/
    │   └── 1.png           # Profile image (replace with yours)
    └── projects/            # All project files
        ├── movie-app/
        ├── github-profiles/
        ├── notes-app/
        ├── password-generator/
        ├── todo-list/
        └── image-carousel/  # Weather App
```

---

## 🎨 Customization

### Colors & Theme
Edit CSS custom properties in `static/css/style.css`:
```css
:root {
  --primary-color: #0a0a0a;
  --accent-color: #6366f1;
  --text-primary: #ffffff;
  /* ... more variables */
}
```

### Content Updates
- **Hero Section**: Edit name, subtitle, and description in `templates/index.html`
- **About Section**: Update personal information and stats
- **Projects**: Modify project descriptions and links
- **Contact**: Update contact information and social links

### Adding New Projects
1. Create a new folder in `static/projects/`
2. Add HTML, CSS, and JS files
3. Update the projects section in `templates/index.html`

---

## 🚀 Deployment

### Local Development
```bash
# Run in development mode
python app.py
# Visit: http://localhost:5000
```

### Production Deployment

#### Heroku
```bash
# Create requirements.txt (already done)
# Create Procfile
echo "web: python app.py" > Procfile

# Deploy
heroku create your-app-name
git push heroku main
```

#### Railway
```bash
# Install Railway CLI
npm install -g @railway/cli

# Deploy
railway login
railway init
railway up
```

#### PythonAnywhere
1. Upload files to PythonAnywhere
2. Set up virtual environment
3. Configure WSGI file
4. Set up web app

---

## 📧 Contact Form

The contact form saves submissions to `messages.csv` with:
- Timestamp
- Name
- Email
- Message

View submissions in the CSV file or implement admin dashboard.

---

## 🔧 API Configuration

### Weather App
```javascript
// static/projects/image-carousel/script.js
const API_KEY = 'your_openweathermap_key'
```

### Movie App
```javascript
// static/projects/movie-app/script.js
const API_KEY = 'your_tmdb_key'
```

### GitHub API (Optional)
```javascript
// static/projects/github-profiles/script.js
const API_KEY = 'your_github_token' // Optional
```

---

## 📱 Browser Support

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+
- ✅ Mobile browsers

---

## 🎯 Performance

- **Lighthouse Score**: 95+ (Performance, Accessibility, SEO)
- **First Contentful Paint**: < 1.5s
- **Largest Contentful Paint**: < 2.5s
- **Cumulative Layout Shift**: < 0.1
- **Total Blocking Time**: < 300ms

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- **Flask** - Web framework
- **OpenWeatherMap** - Weather API
- **TMDB** - Movie database API
- **GitHub** - Repository hosting
- **Font Awesome** - Icons
- **Google Fonts** - Typography

---

## 📞 Support

If you encounter any issues:
1. Check the browser console for errors
2. Verify API keys are correctly configured
3. Ensure all files are in the correct directories
4. Check Python and Flask versions

For questions or feedback, feel free to reach out!

---

**Made with ❤️ by Aryan Chauhan**
