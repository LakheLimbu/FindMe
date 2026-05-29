<div align="center">
  <h1>FindMe Frontend</h1>
  <p><strong>A modern job portal UI built with Next.js 14, TypeScript, and Tailwind CSS.</strong></p>

  <p>
    <img src="https://img.shields.io/badge/Next.js-14-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js">
    <img src="https://img.shields.io/badge/TypeScript-5.x-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">
    <img src="https://img.shields.io/badge/Tailwind_CSS-3.x-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white" alt="Tailwind">
    <img src="https://img.shields.io/badge/React-18-61DAFB?style=flat-square&logo=react&logoColor=black" alt="React">
    <img src="https://img.shields.io/badge/Zustand-State_Management-FF6B35?style=flat-square" alt="Zustand">
  </p>

  <p>
    <a href="#overview">Overview</a> •
    <a href="#tech-stack">Tech Stack</a> •
    <a href="#quick-start">Quick Start</a> •
    <a href="#project-structure">Structure</a> •
    <a href="#api-integration">API</a> •
    <a href="#deployment">Deployment</a>
  </p>
</div>

---

## Overview

FindMe is a full-stack job portal frontend designed to connect job seekers with employers. The UI features a dual-input hero search (job title + location), company profiles, job cards with detailed metadata, and a responsive layout that works across mobile, tablet, and desktop.

The frontend connects to a Django REST API backend and is built for production deployment on Vercel or Docker.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | Next.js 14 (App Router) |
| Language | TypeScript |
| Styling | Tailwind CSS 3 |
| Icons | React Icons |
| HTTP Client | Axios |
| State Management | Zustand |
| Animation | Framer Motion |
| Deployment | Vercel / Docker |

---

## Quick Start

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

```bash
# 1. Navigate to frontend directory
cd frontend

# 2. Install dependencies
npm install

# 3. Configure environment
cp .env.example .env.local
# Edit .env.local and set your API URL
```

**.env.local**
```env
# Development
NEXT_PUBLIC_API_URL=http://localhost:8000

# Production
# NEXT_PUBLIC_API_URL=https://your-django-api-url.com
```

```bash
# 4. Start development server
npm run dev
```

Visit `http://localhost:3000`

### Production Build

```bash
npm run build
npm start
```

---

## Project Structure

```
frontend/
├── src/
│   ├── app/
│   │   ├── layout.tsx           # Root layout with fonts and metadata
│   │   ├── page.tsx             # Home page
│   │   ├── globals.css          # Global styles
│   │   └── (routes)/            # Additional pages
│   ├── components/
│   │   ├── Header.tsx           # Navigation with auth state
│   │   ├── Footer.tsx           # Footer with links
│   │   ├── SearchHero.tsx       # Dual-input hero search section
│   │   ├── JobCard.tsx          # Reusable job listing card
│   │   └── (other components)
│   └── lib/
│       └── api.ts               # Axios client + endpoint helpers
├── public/                       # Static assets
├── next.config.js               # Next.js config
├── tailwind.config.ts           # Tailwind theme config
├── tsconfig.json                # TypeScript config
└── package.json
```

---

## API Integration

This frontend consumes a Django REST Framework backend. All API calls are centralized in `src/lib/api.ts`.

### Endpoints

**Jobs**

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/jobs/` | List all jobs |
| GET | `/api/jobs/<id>/` | Job detail |
| GET | `/api/jobs/search/` | Search jobs |
| GET | `/api/jobs/filter/` | Filter jobs |

**Authentication**

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register/` | Register user |
| POST | `/api/auth/login/` | Login |
| POST | `/api/auth/logout/` | Logout |
| GET | `/api/auth/user/` | Current user |

**Employers**

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/employers/` | List employers |
| GET | `/api/employers/<id>/` | Employer detail |
| GET | `/api/employers/<id>/jobs/` | Employer's job listings |

**Applications**

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/applications/` | Submit application |
| GET | `/api/applications/my-applications/` | User's applications |

### Connecting Mock Data to Real API

```typescript
// src/app/page.tsx
useEffect(() => {
  jobsAPI.getAll({ featured: true })
    .then(res => setFeaturedJobs(res.data))
    .catch(err => console.error(err));
}, []);
```

---

## Pages

| Page | Status |
|------|--------|
| Home (hero search + featured jobs) | Done |
| Header + Footer | Done |
| Job listings with filters | In progress |
| Job detail page | In progress |
| Company profile | In progress |
| Login / Register | In progress |
| User dashboard | In progress |
| Application tracker | In progress |
| Search results | In progress |

---

## Customization

### Brand Colors

Edit `tailwind.config.ts`:

```ts
colors: {
  primary: {
    600: '#0284c7',  // Replace with your brand color
  },
}
```

### Fonts

Current setup in `src/app/layout.tsx`:

- Body: Inter
- Display: Poppins

Replace the Google Fonts import to change both.

---

## Deployment

### Vercel (Recommended)

```bash
npm install -g vercel
vercel login
vercel
```

Set `NEXT_PUBLIC_API_URL` in your Vercel project environment settings.

### Docker

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm install
COPY . .
RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]
```

```bash
docker build -t findme-frontend .
docker run -p 3000:3000 findme-frontend
```

---

## Troubleshooting

**Port 3000 already in use**

```bash
# Mac / Linux
lsof -ti:3000 | xargs kill -9

# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

**CORS errors from Django backend**

```python
# settings.py
INSTALLED_APPS = [..., 'corsheaders']

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    ...
]

CORS_ALLOWED_ORIGINS = [
    'http://localhost:3000',
]
```

**Environment variables not loading**

- Restart the dev server after editing `.env.local`
- All browser-accessible variables must be prefixed with `NEXT_PUBLIC_`
- Confirm `.env.local` is inside `frontend/`, not the project root

---

## Contributing

```bash
# Branch naming
git checkout -b feature/your-feature-name

# Commit format
git commit -m "feat: describe what you added"

# Before opening a PR
- Use TypeScript for all new code
- Test on mobile viewport
- Keep components reusable and typed
```

---

## License

Same as the main FindMe project.

---

<div align="center">
  <p>Part of the <strong>FindMe</strong> project &nbsp;|&nbsp; Frontend v1.0.0</p>
</div>
