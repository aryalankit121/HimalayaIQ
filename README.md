# HimalayaIQ — Smart Nepal Trek Finder 🏔️🇳🇵

**Live application:** [himalayaiq.streamlit.app](https://himalayaiq.streamlit.app/)  
**GitHub:** [aryalankit121/HimalayaIQ](https://github.com/aryalankit121/HimalayaIQ)

**Student:** Ankit Aryal  
**Course:** CIS 3400 — Advanced Programming  
**Project:** Project 2, Fall 2026  
**Selected option:** Option 4 — API-Integrated Web Application

## 1. Project overview

Nepal has many amazing trekking routes, but choosing one can be difficult, especially for someone visiting for the first time. Every trek has different time requirements, costs, difficulty levels, elevations, and seasonal considerations. Comparing all of that information across multiple websites can be overwhelming.

I created **HimalayaIQ** to help travelers narrow down their options. Users enter their available days, budget, experience, travel month, and interests. The application then filters and ranks trekking routes, explaining why each one does or does not match their preferences.

The main audience is **first-time visitors to Nepal and beginner-to-intermediate trekkers**, although more experienced trekkers can use it too. Unlike a static list of destinations, HimalayaIQ combines a custom Python recommendation algorithm with route comparisons, a budget estimator, saved favorites, and live regional weather information.

**Important:** A compatibility score measures how well a trek matches selected preferences. It does **not** measure trekking safety, medical fitness, or the likelihood of successfully completing the trek.

## 2. Application features

- **Explore:** Browse six researched Nepal treks, complete a preference questionnaire, and get ranked recommendations with explanations and experience warnings.
- **Favorites:** Save and remove routes using SQLite. Favorites are shared across visitors to the same deployment (more on this below).
- **Compare:** Compare up to four treks by duration, estimated package cost, difficulty, altitude, region, and interests. View selected elevation landmarks and export a CSV.
- **Budget:** Create an editable travel-cost estimate using package prices, flights, visa, insurance, equipment, daily expenses, tips, extra nights, contingency, and group size. Export the breakdown as a CSV.
- **Weather:** Retrieve a three-day forecast from Open-Meteo for a selected regional or gateway location. The rest of the application still works when the weather service is unavailable.
- **Route details:** View photographs, cultural highlights, trekking considerations, seasonal information, source links, and selected landmark elevations.

The interface uses Himalayan photographs and a Nepal-inspired design, including the Nepali tagline **“हिमालयको यात्रा”** (Journey through the Himalayas). Photo credits and licenses are documented in [`assets/image-credits.json`](assets/image-credits.json) and [`assets/README.md`](assets/README.md).

## 3. Technologies and application architecture

| Technology | Purpose |
|---|---|
| **Python** | Input validation, recommendation scoring, budget calculations, and application logic |
| **Streamlit** | Interactive interface, forms, navigation, and results |
| **SQLite (`sqlite3`)** | Local trek catalog and saved favorites |
| **JSON** | Curated trekking data, sources, and route details |
| **Requests + Open-Meteo API** | Live regional weather forecasts |
| **pandas** | Route comparisons and tables |
| **Pillow** | Local trek image processing |
| **pytest** | Automated tests for the application and edge cases |

### Application pipeline

```mermaid

flowchart TD
    A[User preferences] --> B[Streamlit interface]
    B --> C[Python validation]
    C --> D[Recommendation engine]
    E[Curated treks.json] --> F[(SQLite trek catalog)]
    F --> D
    D --> G[Ranked treks and explanations]

    B --> H[Comparison and budget modules]
    F --> H
    H --> I[Comparisons and cost estimates]

    B --> J[Favorites operations]
    J <--> K[(SQLite favorites table)]

    B --> L[Weather module]
    L <--> M[Open-Meteo API]
    L --> N[Three-day regional forecasts]
```

The code is separated into reusable modules under `himalayaiq/`. For example, `recommender.py` handles ranking, `validation.py` checks inputs, `database.py` manages the catalog, `favorites.py` handles saved treks, `budget.py` calculates costs, and `weather.py` processes API responses. The Streamlit interface is primarily in `app.py` and `himalayaiq/ui.py`.

The original design proposal and architecture sketch are preserved in [`docs/deliverable-1-proposal.md`](docs/deliverable-1-proposal.md).

## 4. How recommendations work

HimalayaIQ uses a **rule-based algorithm**, not a trained machine-learning model.

First, the app checks two constraints: whether the traveler has enough days for a route's listed itinerary and whether their budget reaches its minimum estimated package cost. Routes that do not meet these constraints are excluded, with an explanation.

The remaining treks receive a weighted compatibility score:

| Factor | Weight |
|---|---:|
| Available days | 25% |
| Budget | 20% |
| Travel month | 15% |
| Interests | 20% |
| Trekking experience | 20% |

Each factor is scored separately. Budget receives partial credit when it covers the lower end of an estimated range but not the upper end; interests are scored based on matching tags; and an experience mismatch produces an additional warning. If no interests are selected, the remaining weights are adjusted accordingly.

For example, an eight-day traveler would not be recommended a 14-day package just because its scenery matches their interests. The app explains which requirement excluded it. These weights are transparent design decisions, not a scientifically validated measure of trekking suitability.

## 5. Trekking data and cost assumptions

The current catalog includes these six itineraries:

| Trek | Days in Nepal | Experience expectation |
|---|---:|---|
| Langtang Valley | 10 | Intermediate |
| Mardi Himal | 9 | Intermediate |
| Annapurna Base Camp | 14 | Intermediate |
| Ghorepani Poon Hill | 8 | Beginner |
| Everest Base Camp | 16 | Experienced |
| Manaslu Circuit | 14 | Experienced |

The routes are based on published packages from [Nepal Hiking Team](https://www.nepalhikingteam.com/). Individual source links, review dates, price ranges, and notes are stored in [`data/treks.json`](data/treks.json). The original three routes were reviewed on November 19, 2026, and the additional routes on November 20, 2026.

**Duration** refers to the listed package itinerary, including the specified arrival/departure and transfer days—not just days spent walking. **Budget** is the approximate USD-per-person guided package price, which may change with group size and provider arrangements. International flights, visa, insurance, personal spending, and other extras may not be included. The separate Budget page lets users enter their own estimates for those costs.

Difficulty and package descriptions come from the cited operator. Interest tags and experience expectations are editorial classifications used for recommendations, not independent safety assessments. Landmark elevation charts show selected points rather than full GPS or acclimatization profiles. Travelers should confirm current permits, guide arrangements, prices, and trail conditions before booking.

## 6. Weather and database integration

**Weather:** The app requests three upcoming days of minimum/maximum temperature and precipitation through the [Open-Meteo API](https://open-meteo.com/en/docs). Forecast locations include Dhunche, Pokhara, Namche Bazaar, and Kathmandu, depending on the trek. These are **regional settlements or gateway locations**, not forecasts for an entire high-altitude route. The weather service has timeouts, checks API responses, and displays understandable errors if data cannot be loaded.

**Database:** The application automatically creates `data/himalayaiq.sqlite3` when running locally. The curated JSON file supplies trek records, while SQLite is also used to store favorite trek IDs and timestamps.

One limitation I discovered during testing is that **favorites are shared across visitors to the same deployed app**. I saved a trek in one browser and could see it in an incognito window because there are no individual user accounts. Also, Streamlit Community Cloud does not guarantee that a local SQLite database will survive restarts or redeployments. Favorites should therefore be treated as a shared demonstration feature, not private or permanent cloud storage. Questionnaire preferences and budget inputs are session-based.

## 7. Installation and running locally

The project was developed and tested using **Python 3.13**. On Windows, clone the repository or open your existing project folder in PowerShell:

```powershell
git clone https://github.com/aryalankit121/HimalayaIQ.git
cd HimalayaIQ
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local URL printed by Streamlit, normally `http://localhost:8501`. Press **Ctrl+C** in the terminal to stop the server. No account or API key is required. Internet access is needed to install dependencies and retrieve live weather; the main recommendation, comparison, and budget features can run offline once installed.

For automated testing, install `requirements-dev.txt` instead of `requirements.txt` (or install it afterward).

## 8. Testing and validation

I tested the initial prototype locally and ran its weather-check script. During final development, Codex also added and executed more automated tests. The latest documented local run on **December 5, 2026**, reported **81 tests passed in 33.40 seconds** using Python 3.13.7. The earlier 47- and 76-test results were development milestones, not the current test count.

Tests cover normal recommendations, score calculations, budget boundaries, invalid inputs, missing interests, no-match results, SQLite persistence, favorites, image fallbacks, weather errors, and UI behavior. Live Open-Meteo checks were also performed for four distinct forecast locations during final development.

To run the checks yourself:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe scripts/check_live_weather.py
```

An example edge case is a user selecting fewer days than every available itinerary: the app shows why no routes qualify rather than returning a misleading recommendation. If Open-Meteo times out or returns invalid data, the weather panel displays an error while recommendations remain available.

**Deployment:** The app is published at [himalayaiq.streamlit.app](https://himalayaiq.streamlit.app/). A URL availability check returned HTTP 200, but the latest documented verification did not include a full independent audit of every interaction on the hosted site. The automated results above were obtained locally.

## 9. AI-assisted development disclosure

I used **ChatGPT** to brainstorm and refine the project idea, plan the architecture, think through the recommendation algorithm, and evaluate the progress of the application. I used **OpenAI Codex as the primary coding assistant** to implement and refine much of the Python application, interface, tests, and technical documentation.

My role was to define the application's purpose and scope, decide on features and scoring priorities, evaluate the AI-generated code, make direct changes through iterative prompts, review the resulting application, run local tests, and check whether the output matched the intended behavior.

I reviewed the application and its testing results, and I am prepared to explain its main modules, recommendation logic, database integration, and API use. AI assisted with development, but the project idea, application features, design decisions, review, and final submission remain my responsibility.

## 10. Challenges, limitations, and future improvements

One challenge was making the recommendation results **meaningful and explainable**, instead of merely listing popular treks. Separating hard constraints from weighted preference scoring helped make the results easier to understand and test. Another challenge was integrating live weather without making the rest of the application depend on a successful API response.

Working with Git branches and separate worktrees also taught me how to preserve a working prototype while developing a more complete version. The original prototype and progress documentation remain available in [`docs/deliverable-2-status.md`](docs/deliverable-2-status.md) and [Git history](https://github.com/aryalankit121/HimalayaIQ/tree/79c0344929c66096d0af9b47b0698a1235ee819c).

If I had more time, I would add private user accounts with durable cloud storage, verify route data against more independent sources, support group-size-aware package prices, and eventually build a detailed itinerary planner. For now, HimalayaIQ is a **trek discovery and comparison tool**, not a booking service or a substitute for professional trekking guidance.

---

**Live app:** https://himalayaiq.streamlit.app/  
**Source code:** https://github.com/aryalankit121/HimalayaIQ