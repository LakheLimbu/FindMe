# FindMe Frontend - Quick Start Guide

## 🚀 Quick Setup (5 minutes)

### Step 1: Install Dependencies

```bash
cd frontend
npm install
```

### Step 2: Configure Environment

Copy `.env.example` to `.env.local`:

```bash
cp .env.example .env.local
```

Make sure `NEXT_PUBLIC_API_URL` points to your Django backend:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Step 3: Start Development Server

```bash
npm run dev
```

Visit `http://localhost:3000` in your browser.

---

## 📦 What's Included

✅ **Components Ready to Use**
- Header with navigation
- Footer with links
- Hero search section
- Job cards
- Responsive layout

✅ **Styling Setup**
- Tailwind CSS configured
- Color scheme customized for job portal
- Mobile-first responsive design

✅ **API Integration**
- API client configured
- Ready to connect Django backend
- Endpoint structure defined

---

## 🔧 Configuration

### Connect Django Backend

Update `frontend/.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Ensure Django is running:
```bash
python manage.py runserver 0.0.0.0:8000
```

And has CORS configured:
```python
# Django settings.py
INSTALLED_APPS = [..., 'corsheaders']
MIDDLEWARE = ['corsheaders.middleware.CorsMiddleware', ...]
CORS_ALLOWED_ORIGINS = ['http://localhost:3000']
```

---

## 📂 Project Structure

```
frontend/
├── src/app/              # Pages
│   ├── page.tsx         # Home page
│   ├── layout.tsx       # Main layout
│   └── globals.css      # Global styles
├── src/components/      # Reusable components
│   ├── Header.tsx
│   ├── Footer.tsx
│   ├── JobCard.tsx
│   └── SearchHero.tsx
├── src/lib/             # Utilities
│   └── api.ts          # API client
└── public/             # Static files
```

---

## 🎨 Customization

### Change Colors

Edit `tailwind.config.ts`:

```ts
colors: {
  primary: {
    600: '#your-color', // Main brand color
  }
}
```

### Change Fonts

Edit `src/app/layout.tsx` to import different Google Fonts.

### Update Content

Replace mock job data in `src/app/page.tsx` with real API calls.

---

## 🚀 Build & Deploy

### Production Build

```bash
npm run build
npm start
```

### Deploy to Vercel

```bash
npm install -g vercel
vercel login
vercel
```

### Deploy with Docker

```bash
docker build -t findme-frontend .
docker run -p 3000:3000 findme-frontend
```

---

## 🐛 Troubleshooting

**Port 3000 in use?**
```bash
lsof -ti:3000 | xargs kill -9
```

**Module not found errors?**
```bash
rm -rf node_modules package-lock.json
npm install
```

**API not connecting?**
- Check Django is running on correct port
- Verify CORS is configured in Django
- Check `.env.local` has correct API URL

---

## 📚 Next Steps

1. **Create Jobs Page** - List jobs with filters
2. **Add Job Details Page** - Show full job information
3. **Implement Authentication** - Login/Register pages
4. **Build User Dashboard** - Saved jobs, applications
5. **Add Company Pages** - Company profiles and listings

---

## 🎯 Progress Checklist

- [x] Project structure created
- [x] Tailwind CSS configured
- [x] Header component
- [x] Footer component
- [x] Home page with hero search
- [x] Featured jobs section
- [x] API client setup
- [ ] Jobs listing page
- [ ] Job details page
- [ ] Search/filter functionality
- [ ] Authentication pages
- [ ] User dashboard
- [ ] Company profiles
- [ ] Mobile app optimization

---

## 💡 Tips

- Use `npm run dev` for development with hot reload
- Check browser console for API errors
- Test responsive design with mobile Chrome DevTools
- Keep components small and reusable
- Follow existing code style for consistency

---

## 📞 Support

For issues or questions, refer to:
- `README.md` - Full documentation
- Django backend logs for API errors
- Browser console for frontend errors

Happy coding! 🎉
