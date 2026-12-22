# SafeExit 🛡️

### A safer journey starts with being prepared. 💜

SafeExit is a travel-safety web application developed for **recHERsion Hackathon 2026**. It aims to bring together personal safety tools, trip organization, suspicious travel-message assessment, emergency contingency planning, and discreet assistance in one platform.

The project is currently being improved, with a focus on making its features more reliable and completing unfinished functionality.

🌐 **Live Website:** https://safeexit-one.vercel.app/

---
## 📌 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Technology Stack](#️-technology-stack)
- [Local Development](#-local-development)
- [Deployment Architecture](#-deployment-architecture)
- [Project Structure](#-project-structure)
- [Development Status](#-development-status)
- [Safety and Privacy](#-safety-and-privacy)
- [Limitations](#️-limitations)
- [Acknowledgements](#-acknowledgements)

## 💡 Overview
SafeExit is a women-focused travel safety web application designed to support women navigating journeys independently and confidently.

Travelling alone or through unfamiliar surroundings can involve safety concerns, uncertain situations, suspicious booking or payment requests, and difficulty seeking immediate assistance.

SafeExit aims to address these concerns by bringing together personal safety tools, trip organization, suspicious travel-message assessment, emergency contingency planning, and discreet assistance in one platform.

The goal is to make travel safety more accessible, proactive, and easier to manage through a single platform.

## ✨ Features

### 1. 📍 Live Safety

Designed to help users stay connected with trusted contacts during a journey.

- Location sharing with trusted contacts.
- Safety check-ins.
- Trusted-contact dashboard.
- SOS and missed check-in alerts.
- Time-limited sharing sessions.

**Status:** Under development. Live tracking and some related functionality are not yet fully operational.

### 2. 🧳 Trip Overview & My Trips

A space intended to help users organise and review their travel information.

- Organise trip details.
- Review planned journeys.
- Keep travel planning and safety tools together.

### 3. 🔎 SafeExit Verify

A tool intended to help users assess potentially suspicious travel-related messages, booking requests, and payment communications.

- Identify possible warning signs.
- Encourage verification through official booking platforms and payment channels.
- Provide practical next steps.

*SafeExit Verify is an awareness and decision-support feature, not a definitive fraud detection system.*

### 4. 🧭 Plan B Protocol

Encourages users to think ahead and prepare for unexpected changes during a journey.

- Consider possible travel disruptions.
- Explore alternative plans.
- Identify practical next steps.

### 5. 🤝 Discreet Help

Provides ideas for situations where asking for help openly may feel uncomfortable or unsafe.

- Discreet phrases and communication ideas.
- Suggestions for seeking assistance.
- Practical safety considerations.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Website structure |
| CSS3 | Styling and layout |
| JavaScript | Client-side interactions |
| Node.js / npm | Project development environment |
| Netlify Functions | Serverless backend functionality |
| Drizzle ORM | Database interaction |
| Netlify Database | Database integration |

The project also uses TypeScript and Drizzle Kit for database-related development tasks.


## 💻 Local Development

Follow these steps to run SafeExit on your local machine.

### Prerequisites

Make sure you have the following installed:

- Node.js and npm
- Netlify CLI (available in your system PATH)
- Git

### Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/anishashenoy1/SafeExit.git
   ```

2. Navigate to the project directory:

   ```bash
   cd SafeExit
   ```

3. Install the project dependencies:

   ```bash
   npm install
   ```

4. Start the local development server:

   ```bash
   npm run dev
   ```

5. Open the application at:

   `http://localhost:8889`

### Offline Development

To start Netlify Dev in offline mode, run:

```bash
npm run dev:local
```

Note that database-dependent features may require additional local database configuration.

### Deployment Architecture

SafeExit uses a static frontend and a serverless backend architecture.

- **Frontend:** The website is deployed on Vercel.
- **Frontend files:** HTML, CSS and JavaScript files are served from the `public/` directory.
- **Backend:** Netlify Functions are used for server-side API operations.
- **Database:** Netlify Database is used for persistent data storage.
- **Local development:** Netlify CLI is used to serve the application and handle local function routing.

The frontend communicates with backend functionality through API requests.

### Project Architecture

SafeExit uses a static frontend served from the `public/` directory and serverless backend functions stored in `netlify/functions/`.

There is no separate frontend build step. Netlify Dev handles local serving and function routing.


## 📂 Project Structure

The repository currently contains the following top-level structure:

```text
SafeExit/
├── db/
├── netlify/
├── public/
├── scripts/
├── .gitignore
├── AGENTS.md
├── drizzle.config.ts
├── netlify.toml
├── package.json
├── package-lock.json
└── README.md
```

Additional application files and backend implementation are organised within the respective directories.

## 🚧 Development Status

SafeExit is an ongoing project originally developed for recHERsion Hackathon 2026.

The current Vercel deployment is available for preview, but the application is not yet fully complete.

Current areas for improvement include:

- Resolving inconsistencies across the application.
- Completing and testing live location tracking.
- Improving location-sharing and safety-related functionality.
- Reviewing backend integrations and data handling.
- Testing features and improving overall reliability.

Development and testing are ongoing.

### Future Improvements

Some areas planned for further development include:

- Improving API error handling and response validation.
- Strengthening frontend reliability and accessibility.
- Completing and testing live location-sharing functionality.
- Improving backend integration and data consistency.
- Introducing automated tests for important application features.
- Improving responsive behaviour across different devices.

These improvements will be addressed as development progresses.

## 🔒 Safety and Privacy

SafeExit aims to support safer and more informed travel decisions.

- Share personal and location information only with trusted contacts.
- Avoid sharing private links publicly.
- Verify suspicious booking and payment requests through official channels.
- Review website permissions before sharing sensitive information.
- Do not rely exclusively on the application during an emergency.

## ⚠️ Limitations

SafeExit is intended as a travel-safety support tool. It does not guarantee personal safety, prevent every scam, or replace emergency services.

Some features, particularly those involving live location tracking, backend integrations, notifications, and persistent data, are still under development or require further testing.

Users should not rely on incomplete features for emergency assistance.

## 🙌 Acknowledgements

Developed as a project for **recHERsion Hackathon 2026**, with the aim of making travel safety more accessible, proactive, and practical.

---

**SafeExit — Because being prepared is part of travelling safely.**
