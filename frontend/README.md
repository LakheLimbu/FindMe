# FindMe Frontend - Modern Job Portal UI

A polished, interactive React-based frontend for the FindMe job portal, inspired by KumariJob design with modern TypeScript, Tailwind CSS, and Next.js.

## Features

✨ **Modern Design**
- Clean, professional UI matching KumariJob standards
- Responsive design for mobile, tablet, and desktop
- Smooth animations and transitions
- Dark mode ready

🎯 **Key Features**
- Advanced job search and filtering
- Hero section with dual input search (job title & location)
- Featured jobs showcase
- Company profiles
- Job cards with detailed information
- Responsive navigation
- Mobile-friendly footer

⚡ **Technical Stack**
- **Framework**: Next.js 14 (React 18)
- **Styling**: Tailwind CSS 3
- **Language**: TypeScript
- **Icons**: React Icons
- **API Client**: Axios
- **State Management**: Zustand (ready for implementation)
- **Animation**: Framer Motion (ready for implementation)

## Project Structure

```
frontend/
├── src/
│   ├── app/
│   │   ├── layout.tsx          # Root layout
│   │   ├── page.tsx            # Home page
│   │   ├── globals.css         # Global styles
│   │   └── (other pages)
│   ├── components/
│   │   ├── Header.tsx          # Navigation header
│   │   ├── Footer.tsx          # Footer
│   │   ├── SearchHero.tsx      # Hero search section
│   │   ├── JobCard.tsx         # Job listing card
│   │   └── (other components)
│   └── lib/
│       └── api.ts             # API client configuration
├── public/                      # Static assets
├── next.config.js              # Next.js configuration
├── tailwind.config.ts          # Tailwind configuration
├── tsconfig.json               # TypeScript configuration
└── package.json

```

## Setup & Installation

### 1. Install Dependencies

```bash
cd frontend
npm install
# or
yarn install
```

### 2. Configure Environment Variables

Create a `.env.local` file in the frontend directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

If deploying to production:
```env
NEXT_PUBLIC_API_URL=https://your-django-api-url.com
```

### 3. Start Development Server

```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`

### 4. Build for Production

```bash
npm run build
npm start
# or
yarn build
yarn start
```

## API Integration

### Connecting to Django Backend

The frontend is configured to work with your Django backend. Update the API URL in `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Available API Endpoints (Expected)

The following endpoints should be available in your Django backend:

**Jobs**
- `GET /api/jobs/` - List all jobs
- `GET /api/jobs/{id}/` - Get job details
- `GET /api/jobs/search/` - Search jobs
- `GET /api/jobs/filter/` - Filter jobs

**Authentication**
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout
- `GET /api/auth/user/` - Get current user

**Employers**
- `GET /api/employers/` - List employers
- `GET /api/employers/{id}/` - Get employer details
- `GET /api/employers/{id}/jobs/` - Get employer's jobs

**Applications**
- `POST /api/applications/` - Submit job application
- `GET /api/applications/my-applications/` - Get user's applications

See `src/lib/api.ts` for the complete API client configuration.

## Pages to Create (In Progress)

### Completed
- ✅ Home page with hero search and featured jobs
- ✅ Header with navigation
- ✅ Footer with company info

### In Development
- Jobs listing page with filters
- Job details page
- Company profile page
- User authentication (login/register)
- User dashboard
- Job application tracking
- Search results page
- Training programs page
- Blog/Career tips page

## Customization

### Colors

Edit `tailwind.config.ts` to change the color scheme:

```ts
colors: {
  primary: {
    600: '#0284c7',  // Change to your brand color
  },
}
```

### Fonts

The project uses:
- **Body**: Inter (system sans-serif)
- **Display**: Poppins (headings)

Edit `src/app/layout.tsx` to change fonts.

### Content

Replace mock data in components with real API calls. Example:

```typescript
// In src/app/page.tsx
useEffect(() => {
  jobsAPI.getAll({ featured: true })
    .then(res => setFeaturedJobs(res.data))
    .catch(err => console.error(err));
}, []);
```

## Responsive Breakpoints

- **Mobile**: < 640px
- **Tablet**: 640px - 1024px
- **Desktop**: > 1024px

All components are mobile-first and tested on various screen sizes.

## Performance Optimization

- Next.js automatic code splitting
- Image optimization (configured for remote images)
- CSS-in-JS with Tailwind for minimal CSS
- Server-side rendering for SEO

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Development Tips

### Add New Page

1. Create a new folder in `src/app/` with `page.tsx`
2. Follow the same pattern as existing pages
3. Use the `Header` and `Footer` components

### Add New Component

1. Create in `src/components/`
2. Use TypeScript with proper typing
3. Follow the existing component structure
4. Make it reusable and responsive

### Styling Guidelines

- Use Tailwind classes for styling
- Use custom CSS in `globals.css` for global styles
- Avoid inline styles
- Use semantic HTML

## Deployment

### Vercel (Recommended for Next.js)

```bash
npm install -g vercel
vercel login
vercel
```

### Docker

Create a `Dockerfile`:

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

Build and run:
```bash
docker build -t findme-frontend .
docker run -p 3000:3000 findme-frontend
```

## Troubleshooting

### Port 3000 already in use

```bash
# On Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# On Mac/Linux
lsof -ti:3000 | xargs kill -9
```

### CORS errors when connecting to Django

Ensure Django has CORS properly configured:

```python
# settings.py
INSTALLED_APPS = [
    ...
    'corsheaders',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    ...
]

CORS_ALLOWED_ORIGINS = [
    'http://localhost:3000',
    'http://127.0.0.1:3000',
]
```

### Environment variables not loading

- Restart the dev server after changing `.env.local`
- Variables must start with `NEXT_PUBLIC_` to be available in the browser
- Check that `.env.local` is in the `frontend/` directory (not root)

## Contributing

1. Follow the existing code style
2. Use TypeScript for new code
3. Create responsive components
4. Test on mobile devices
5. Update this README if adding major features

## License

Same as the main FindMe project

## Support

For issues or questions, please contact the development team or open an issue on the project repository.

---

**Last Updated**: November 2025
**Version**: 1.0.0
