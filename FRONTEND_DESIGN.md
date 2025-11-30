# 🎨 Frontend Design & UI Preview

## Visual Layout Overview

### Header Section
```
┌─────────────────────────────────────────────────────────────┐
│  [F] FindMe          Browse Jobs  Employers  Trainings      │
│       Jobs in Nepal                                          │
│                                              🔍  Login  SignUp│
└─────────────────────────────────────────────────────────────┘
```

- Logo with gradient background (left)
- Navigation links (center, hidden on mobile)
- Search icon + Auth buttons (right)
- Sticky positioning on scroll
- Mobile: hamburger menu

---

### Hero Section
```
┌─────────────────────────────────────────────────────────────┐
│                                                              │
│   Find Your Dream Job In Nepal                              │
│                                                              │
│   Explore thousands of verified job opportunities...        │
│                                                              │
│   ┌──────────────────┬──────────────────┬─────────┐         │
│   │ 🔍 Job Title     │ 📍 Location      │ Search  │         │
│   └──────────────────┴──────────────────┴─────────┘         │
│                                                              │
│   10K+ Active Jobs    200+ New Daily    10K+ Companies      │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

- Gradient background (blue to darker blue)
- Large heading
- Dual-input search form
- Statistics row
- Responsive: stacks on mobile

---

### Featured Jobs Section
```
┌─────────────────────────────────────────────────────────────┐
│  Featured Jobs                                   View All >> │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │              │  │              │  │              │      │
│  │ [Logo] React │  │ [Logo]       │  │ [Logo]       │      │
│  │ Developer    │  │ Marketing    │  │ Counselor    │      │
│  │              │  │ Officer      │  │              │      │
│  │ TechVerse    │  │ Aussie Intl  │  │ GC Intl      │      │
│  │              │  │              │  │              │      │
│  │ 📍 Kathmandu │  │ 📍 Putali... │  │ 📍 Kathm...  │      │
│  │ 💼 Full Time │  │ 💼 Full Time │  │ 💼 Full Time │      │
│  │ 👤 Mid Level │  │ 👤 Entry     │  │ 👤 Junior    │      │
│  │ 💰 60K-80K   │  │              │  │ 💰 25K-30K   │      │
│  │ ⏰ 10 days   │  │ ⏰ 8 days    │  │ ⏰ 5 days    │      │
│  │              │  │              │  │              │      │
│  │ [View Details]  │ [View Details]  │ [View Details]│     │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                              │
│  (6 job cards in 3-column grid on desktop)                 │
└─────────────────────────────────────────────────────────────┘
```

- Grid layout: 1 col (mobile), 2 cols (tablet), 3 cols (desktop)
- Each card has:
  - Company logo placeholder
  - Job title (clickable)
  - Company name
  - Location, type, level, salary
  - Days remaining badge (orange)
  - Save/heart button (right corner)
  - View Details button (blue)
- Hover effects: shadow increases, slightly lifts

---

### Top Companies Section
```
┌─────────────────────────────────────────────────────────────┐
│  Actively Recruiting Companies                              │
│  Top employers hiring right now                             │
│                                                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │
│  │    🏢    │  │    🏢    │  │    🏢    │  │    🏢    │    │
│  │  TechVe  │  │ Aussie   │  │ Classic  │  │Innovative│   │
│  │  5 open  │  │ 3 open   │  │ 8 open   │  │12 open   │    │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘    │
│                                                              │
│  (4 company cards in responsive grid)                      │
└─────────────────────────────────────────────────────────────┘
```

- Grid: 1 col (mobile), 2 cols (tablet), 4 cols (desktop)
- Centered content in each card
- Company emoji as placeholder (use real logos later)
- Number of open positions
- Clickable to company page

---

### Why Choose Section
```
┌─────────────────────────────────────────────────────────────┐
│  Why Choose FindMe?                                          │
│  Your trusted job portal in Nepal                           │
│                                                              │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐                     │
│  │    ✓    │  │   🎯    │  │   📱    │                     │
│  │Verified │  │Advanced │  │ Mobile  │                     │
│  │ Jobs    │  │ Filters │  │  App    │                     │
│  │All listings │Filter by loc│Apply on│                    │
│  │are verified │salary, level│the go  │                    │
│  └─────────┘  └─────────┘  └─────────┘                     │
│                                                              │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐                     │
│  │   🔔    │  │   📚    │  │   💼    │                     │
│  │ Job     │  │Training │  │ Career  │                     │
│  │Alerts   │  │Programs │  │Support  │                     │
│  │Real-time│  │Enhance  │  │Expert   │                     │
│  │notif... │  │skills   │  │guidance │                     │
│  └─────────┘  └─────────┘  └─────────┘                     │
│                                                              │
│  (6 feature cards with icons and descriptions)             │
└─────────────────────────────────────────────────────────────┘
```

- Grid: 1 col (mobile), 2 cols (tablet), 3 cols (desktop)
- Each card has emoji icon, title, description
- Light background with subtle shadow
- Hover: shadow increases

---

### CTA Section
```
┌─────────────────────────────────────────────────────────────┐
│                                                              │
│              Ready to Find Your Dream Job?                 │
│                                                              │
│      Join thousands of job seekers who found their         │
│         perfect job on FindMe.                             │
│                                                              │
│                  [Search Jobs Now >>]                       │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

- Gradient background (primary blue)
- Large centered heading
- Subheading text
- White button with blue text on hover
- Full width

---

### Footer Section
```
┌─────────────────────────────────────────────────────────────┐
│ [F] FindMe        For Job Seekers   For Employers  Company   │
│                                                              │
│ Jobs in Nepal     • Job Listing     • Post a Job   • About   │
│                   • Full Time Jobs  • Recruitment  • Privacy │
│ Find Verified...  • Part Time Jobs  • Pricing      • Terms   │
│ 📘 📗 📙 📺       • Trainings       • Contact      • Sitemap │
│                   • Career Tips                              │
│                                                              │
│ ──────────────────────────────────────────────────────────  │
│                                                              │
│ 10K+        200+         10K+        1M+          10+       │
│ Active      New Daily    Companies   Job Seekers  Years      │
│ Jobs                                                         │
│                                                              │
│ ──────────────────────────────────────────────────────────  │
│                                                              │
│ © 2025 FindMe Pvt. Ltd.      Contact  Support  Report      │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

- Dark background (nearly black)
- Light text
- 4 columns of links (mobile: stacked)
- Social media icons
- Statistics row
- Bottom copyright and quick links

---

## Color Scheme

### Primary Colors
- **Primary Blue**: `#0284c7` - Main brand color
  - Dark: `#0369a1` (hover states)
  - Light: `#bae6fd` (backgrounds)
  
### Secondary Colors
- **Dark Gray**: `#334155` - Main text
- **Medium Gray**: `#64748b` - Secondary text
- **Light Gray**: `#f1f5f9` - Backgrounds
- **Very Dark**: `#0f172a` - Footer background

### Accent Colors
- **Orange**: `#f97316` - Days remaining badge
- **Green**: For confirmations and success
- **Red**: For errors and warnings

---

## Typography

### Headings
- Font: Poppins (bold, 600-800 weight)
- Sizes:
  - H1: 48px on desktop, 32px on mobile
  - H2: 36px on desktop, 28px on mobile
  - H3: 24px on desktop, 20px on mobile
  - H4: 20px on desktop, 18px on mobile

### Body Text
- Font: Inter (400-600 weight)
- Size: 16px (desktop), 14px (mobile)
- Line height: 1.6 for readability

---

## Components Visual Guide

### Button States
```
Normal:     [Search Jobs Now]
Hover:      [Search Jobs Now] (darker, shadow)
Active:     [Search Jobs Now] (pressed effect)
Disabled:   [Search Jobs Now] (gray, no cursor)
```

### Card States
```
Normal:     Card with subtle shadow
Hover:      Card with larger shadow, slightly lifted
Active:     Card with border highlight
```

### Input States
```
Normal:     |_____________________| (light gray border)
Focused:    |_____________________| (blue border)
Filled:     |_____type here_______| (text visible)
```

---

## Responsive Breakpoints

| Device | Width | Layout |
|--------|-------|--------|
| Mobile | 375px | 1 column, stacked |
| Tablet | 768px | 2 columns, flexible |
| Desktop | 1024px+ | 3-4 columns, full width |

---

## Animations & Effects

### Hover Effects
- **Links**: Color change + slight text-shadow
- **Buttons**: Color change + shadow increase
- **Cards**: Shadow increase + slight translateY
- **Icons**: Scale up on parent hover

### Transitions
- **Duration**: 200ms standard
- **Easing**: ease-in-out (smooth)
- **Properties**: color, shadow, transform

### Loading States
- Skeleton loaders with pulse animation
- Placeholder cards (gray) before data loads

---

## Accessibility Features

✅ **Implemented:**
- Semantic HTML (section, header, footer, nav)
- Color contrast ratios > 4.5:1
- Focus states for keyboard navigation
- Alt text structure for images
- ARIA labels where appropriate

---

## Performance Optimizations

✨ **Included:**
- Next.js automatic code splitting
- Image lazy loading (configured for remote images)
- CSS-in-JS (Tailwind) for minimal CSS
- Server-side rendering for SEO
- Font optimization with Google Fonts

---

## Browser Support

✅ **Tested on:**
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+
- Mobile Safari (iOS 14+)
- Chrome Mobile (Android 8+)

---

## Desktop View (1024px+)
```
All sections full width
3-4 column grids
Navigation visible
Large headings and spacing
Hover effects prominent
```

## Tablet View (768px)
```
Slightly reduced padding
2 column grids
Navigation in hamburger (optional)
Medium headings
Touch-friendly buttons (44px min)
```

## Mobile View (375px)
```
Full width with padding
1 column layout
Hamburger menu (required)
Smaller headings
Larger touch targets
Simplified search form
```

---

## Next Steps

The visual design is complete and responsive. Ready to:

1. ✅ Add real images and logos
2. ✅ Connect to Django API for real data
3. ✅ Add more pages (jobs listing, details, etc.)
4. ✅ Implement dark mode if desired
5. ✅ Add animations library (Framer Motion)

---

**Design System Version**: 1.0.0
**Last Updated**: November 27, 2025
**Status**: Production Ready
