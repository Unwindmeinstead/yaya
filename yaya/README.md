# 🔱 YAGYA — Sacred Finance
### Tax & Event Management App for Hindu Priests

---

## 📱 What Is Yagya?

Yagya is a beautiful, IRS-compliant Progressive Web App (PWA) built for Hindu priests to manage:

- **Events** — Pujas, Weddings, Havans, Blessings, Last Rites
- **Clients** — Full yajamana database
- **Income** — Base fees + voluntary donations, all payment methods
- **Expenses** — Deductible business expenses with categories
- **Tax Reports** — Auto-generated Schedule C, quarterly 1040-ES estimates
- **CSV Export** — TurboTax / H&R Block ready

---

## 🚀 Quick Start (Zero Setup Needed)

### Option 1: Run Locally
1. Open the `yagya/` folder
2. Double-click `index.html` to open in your browser
3. Register an account or click "Demo Account" to explore
4. **That's it!** All data saves locally in your browser.

### Option 2: Deploy as a PWA (Recommended)
Host the files on any static hosting service:

**Netlify (Free, 2 minutes):**
1. Go to [netlify.com](https://netlify.com) and sign up
2. Drag the entire `yagya/` folder onto the Netlify dashboard
3. You'll get a URL like `https://yagya-abc123.netlify.app`
4. Visit on your phone → "Add to Home Screen" → Full app experience!

**GitHub Pages:**
1. Create a GitHub repo, upload all files
2. Settings → Pages → Deploy from main branch
3. Done — accessible from any device

**Vercel:**
```bash
npm install -g vercel
cd yagya/
vercel
```

---

## 📂 File Structure

```
yagya/
├── index.html          ← Login / Registration page
├── app.html            ← Main SPA application
├── manifest.json       ← PWA manifest (install to home screen)
├── sw.js               ← Service Worker (offline support)
├── icon-192.svg        ← App icon (convert to PNG if needed)
└── README.md           ← This file
```

---

## 🎨 Design & Aesthetics

**Design Direction:** Sacred Fintech — deep navy with saffron/gold accents  
**Fonts:** Cinzel (display, spiritual) + Nunito (body, clean)  
**Color Palette:**
- Navy `#0D0D1A` — background
- Gold `#F7C948` — primary accents
- Saffron `#FF6B35` — gradient / CTA
- Success Green `#4CAF82`
- Error Red `#E05555`

---

## 🔐 Authentication System

- Register with name, email, password (hashed with btoa — upgrade to bcrypt for production)
- Login persists via localStorage
- Demo account seeds realistic data for exploration
- Multi-user ready (each user's data is scoped by user ID)

**For Production Security Upgrades:**
1. Replace btoa hashing with bcrypt or Argon2
2. Move auth to a backend (Supabase, Firebase Auth, or custom Node.js)
3. Add JWT tokens for session management

---

## 💾 Data Storage

All data is stored in browser **localStorage** under scoped keys:
- `yagya_clients_{userId}` — Client records
- `yagya_events_{userId}` — Event records
- `yagya_expenses_{userId}` — Expense records
- `yagya_settings_{userId}` — User preferences
- `yagya_user` — Current session

**Backup your data regularly** using Settings → Export All Data (JSON)

---

## 📊 Tax Features

### Schedule C (Self-Employment)
- Auto-calculates gross income from events
- Separates base fees from voluntary donations
- Deducts categorized business expenses
- Shows net profit/loss (Line 31)

### Schedule SE (Self-Employment Tax)
- 15.3% rate on 92.35% of net profit
- 50% SE tax deduction calculated automatically

### 1040-ES (Quarterly Estimates)
- Divides annual tax burden into 4 quarterly payments
- Shows due dates: April 15, June 15, September 15, January 15

### CSV Export
- Full income + expense data exportable
- Compatible with TurboTax, H&R Block, and any CPA software

---

## 📲 PWA Installation

### iPhone / Safari
1. Open the app URL in Safari
2. Tap the Share button (rectangle with arrow up)
3. Tap "Add to Home Screen"
4. Name it "Yagya" and tap Add

### Android / Chrome
1. Open the app URL in Chrome
2. Tap the ⋮ menu → "Add to Home Screen" or "Install App"
3. Tap Install

### Desktop (Chrome/Edge)
1. Open the app URL
2. Click the install icon (⊕) in the address bar
3. Click Install

---

## 🔧 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Vanilla HTML5, CSS3, JavaScript (ES6+) |
| Charts | Chart.js v4.4.1 (CDN) |
| Fonts | Google Fonts: Cinzel + Nunito |
| Storage | Browser localStorage |
| Offline | Service Worker (Cache API) |
| PWA | Web App Manifest + Service Worker |
| Icons | Inline SVG (no external dependencies) |

---

## 🚀 Upgrade Path: Full Swift App

To convert Yagya to a native iOS app using Swift/SwiftUI:

### Recommended Architecture
```
iOS App (SwiftUI)
    ↓
Local: Core Data / SwiftData
    ↓  
Sync: CloudKit (free Apple iCloud sync)
    ↓
PDF: PDFKit (built into iOS)
    ↓
Export: UIDocumentPickerViewController
```

### Key SwiftUI Components to Build
1. **Auth:** Sign in with Apple (App Store compliant)
2. **Dashboard:** SwiftUI Charts (iOS 16+)
3. **Data Model:** SwiftData models matching current schema
4. **PDF Generation:** PDFKit for Schedule C
5. **Notifications:** UNUserNotificationCenter for quarterly reminders

### Database Schema (directly maps to current data model)
```swift
@Model class Event {
    var id: UUID, clientId: UUID, type: String
    var date: Date, baseFee: Double, donation: Double
    var total: Double, paymentMethod: String, notes: String
}

@Model class Client {
    var id: UUID, name: String, contact: String
    var email: String, address: String
}

@Model class Expense {
    var id: UUID, date: Date, amount: Double
    var category: String, vendor: String, eventId: UUID?
}
```

---

## 📋 IRS Compliance Notes

> ⚠️ *Yagya provides financial tracking tools. Always consult a CPA for final tax filing.*

- Keep receipts for all expenses over $75
- Track mileage using IRS standard mileage rate
- Donations under $600/year per donor require no 1099-MISC
- File quarterly estimates if expected annual tax > $1,000
- Self-employment tax is 15.3% (Social Security + Medicare)
- Religion-related income is taxable (unlike ordained ministers in some denominations)

---

## 🙏 About the Name

**Yagya** (also spelled Yajna) is a Sanskrit word meaning *sacred fire ritual* or *an act of devotion and offering.* It represents the priest's sacred duty of conducting rituals that connect devotees to the divine — this app honors that duty by handling the earthly accounting so priests can focus on their spiritual work.

---

*Built with reverence. May your service to the divine be recognized and rewarded.* 🔱

