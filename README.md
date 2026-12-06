# HimalayaIQ — Smart Nepal Trek Finder

**[Open the public HimalayaIQ application](https://himalayaiq.streamlit.app/)**

A Python/Streamlit application, available online through Streamlit Community Cloud or runnable locally, for exploring Nepal's trekking routes, comparing preference compatibility, saving favorites and planning approximate costs. The approved final application is on `main`. The `feature/final-development` branch and separate `HimalayaIQ-Final` worktree remain available as a backup. Deliverable 2 is preserved in Git history at `79c0344` and in `docs/deliverable-2-status.md`.

## Run on Windows

Use Python 3.13 (verified with 3.13.7). Open PowerShell in the `HimalayaIQ` repository worktree on `main`:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the printed local URL, normally http://localhost:8501. No activation, execution-policy change, API key, account or deployment is needed. Use `requirements.txt` instead for application-only installation. Internet is required for dependency installation and live forecasts; catalog, images, favorites, comparisons and budget calculations work offline afterward. Stop the server with Ctrl+C.

## Features

- **Explore:** six sourced itineraries; preference questionnaire; ranked cards with factor-level explanations and independent experience warnings.
- **Favorites:** add, view and remove favorites in the installation’s shared SQLite database; local persistence depends on retaining the database file, and cloud persistence is not guaranteed.
- **Compare:** choose up to four routes; photographs, region, duration, costs, difficulty, experience, altitude and interests; CSV export.
- **Budget:** editable package price, daily extras, flights, visa, insurance, equipment, tips, extra nights, contingency and party size; category breakdown and CSV export.
- **Weather:** live three-day forecasts at verified settlement locations, clear location context, missing-value handling and errors that do not disable recommendations.
- **Route details:** cultural highlights, route considerations, seasons, sources and selected landmark elevation charts.
- **Local photographs:** six destination-specific Wikimedia Commons images with visible attribution, stored licenses and fallback behavior for missing/corrupt files.

Input values persist when switching screens within a session. Favorites persist across local application restarts while the SQLite file remains available; cloud persistence is not guaranteed. Budget scenarios and preferences are session-only; export a budget CSV to keep its category amounts.

## Curated routes and provenance

| Profile | Days in Nepal | Editorial experience expectation | Primary source |
|---|---:|---|---|
| Langtang Valley | 10 | Intermediate | [Package](https://www.nepalhikingteam.com/package/langtang-valley-trek) |
| Mardi Himal | 9 | Intermediate | [Package](https://www.nepalhikingteam.com/package/mardi-himal-trek) |
| Annapurna Base Camp | 14 | Intermediate | [Package](https://www.nepalhikingteam.com/package/annapurna-base-camp-trek) |
| Ghorepani Poon Hill | 8 | Beginner | [Package](https://www.nepalhikingteam.com/package/annapurna-panorama-trek) |
| Everest Base Camp | 16 | Experienced | [Package](https://www.nepalhikingteam.com/package/everest-base-camp-trek) |
| Manaslu Circuit | 14 | Experienced | [Package](https://www.nepalhikingteam.com/package/manaslu-circuit-trek) |

`data/treks.json` stores URLs, review dates, group-price context, cultural highlights and altitude qualifications. Original profiles were reviewed November 19, additions November 20, 2026. These first-party sources establish the operator's specific products, not independent safety assessments or market-wide pricing. Difficulty labels follow the operator; experience expectations and interest tags are editorial. The original three profiles' classifications remain unchanged.

**Duration:** Kathmandu arrival through departure, including listed transfers and city stays, not walking days alone. International travel days and additional delays are extra. Everest's selected package includes its stated buffer day and scheduled Lukla flights. Fixed published durations have equal minimum/maximum fields; the app never invents shorter itineraries.

**Budget:** USD per person for the guided package, not the whole holiday. Ranges span advertised party-size tiers. The low price may require a larger group; the form does not infer a solo quote, availability or group discount.

General inclusions: listed shared accommodation, city breakfasts, trekking meals, listed airport/ground transfers, guide/porter services, package permits and administration/taxes. Route-specific notes override these general assumptions. Everest includes scheduled Lukla flights; some packages include tea/coffee and selected showers.

General extras: international flights, visa, traveler insurance, unlisted city meals, personal equipment, tips, snacks, water, unlisted drinks, showers, Wi-Fi/charging, upgrades, extra nights and delay/emergency expenses. Check exact inclusions with the provider. The budget estimator adds only user-entered extras to the package; default zeros mean **not estimated**, not free. Party total multiplies per-person assumptions without inferring discounts. Contingency applies to all entered categories. Money uses decimal rounding at category level.

**Elevations:** charts compare selected published landmark heights. They are not continuous elevation profiles, distance plots, day-by-day plans or acclimatization advice. Optional/alternative viewpoints are labeled. The source's conflicting optional Manaslu base-camp altitudes are not plotted. Langtang's Kyanjin altitude discrepancy and ABC's December-season discrepancy are disclosed in route notes/sources.

## Photographs and Nepal identity

A locally stored Poon Hill panorama, Himalayan blue, forest turquoise, crimson and warm gold frame the interface. The supplied Nepali tagline “हिमालयको यात्रा” accompanies the branding; English remains primary. Responsive navigation, consistently sized cards and uncropped photographs in expanded details preserve readable route context. Photo credits remain visible, including in the hero. No remote fonts or additional imagery dependencies are required.

Images are stored in `assets/treks/`. [Image credits](assets/image-credits.json) record creators, Commons pages, download URLs, licenses, review dates, captions and display cropping. Preserve those credits when redistributing. [Asset notes](assets/README.md) explain per-photo licenses. Photos of optional or higher variants are explicitly captioned; Nepal-side Everest imagery was verified and Tibet-side search results excluded. Each card's image has descriptive alternative text. No external image URL is needed at runtime.

## Explainable scoring

`recommend()` validates preferences, filters out routes exceeding available days or minimum package budget, and ranks the remaining routes. No constraint is silently relaxed.

| Factor | Weight | Compatibility |
|---|---:|---|
| Duration | 25% | Full credit when the complete itinerary fits |
| Budget | 20% | 50% at minimum estimate, linearly increasing to 100% at maximum |
| Travel month | 15% | 100% in listed preferred months; 25% otherwise |
| Interests | 20% | Fraction of distinct selected interests matched |
| Experience | 20% | 100% at/above editorial expectation; 50% one level below; 0% two below |

`range_compatibility()` supports sourced duration/cost ranges: zero below minimum, 0.5–1 within, one at/above maximum. No interests removes that factor and normalizes the rest. Custom weights must be finite/nonnegative and leave an active positive factor; scaling prevents numeric overflow. Scores sort before rounding, then alphabetically for ties. More available time/budget never penalizes a route. Experience warnings are calculated independently and remain even with zero experience weight.

**Compatibility is preference fit, never trekking safety or medical fitness.** The weights are transparent design choices, not a trained or validated predictive model. Weather and budget-estimator outputs do not alter questionnaire inputs or ranking.

## SQLite and modules

The app initializes `data/himalayaiq.sqlite3` automatically; the data folder must be writable. JSON is the curated catalog's source of truth. Seed hashes trigger transactional refreshes of the `treks` cache. The additive `favorites(trek_id, saved_at)` table is independent and never cleared by catalog refresh. Unavailable saved route IDs remain visible for explicit removal. Favorites are shared by everyone using the same installation, including visitors to the public deployment; there is no authentication, per-user isolation or synchronization between local and hosted installations. For local backups, copy the database file while the app is stopped to preserve favorites. Do not delete it to reset the catalog.

| Module | Responsibility |
|---|---|
| `app.py` | Entry point, navigation and retained widget state |
| `presentation.py`, `styles.css` | Accessible photo hero, local image fallback and responsive theme |
| `himalayaiq/ui.py` | Reusable views and error presentation |
| `models.py` | Trek, preferences and recommendation dataclasses |
| `validation.py` | Preference, seed and elevation validation |
| `database.py` | Validated JSON loading and SQLite catalog synchronization |
| `recommender.py` | Modular filtering, scoring, warnings and explanations |
| `favorites.py` | Parameterized SQLite favorite operations |
| `budget.py` | Validated, decimal-based budget calculations |
| `catalog.py` | Comparison records and safe local image resolution |
| `weather.py` | HTTP client, timeouts and forecast parsing |
| `assumptions.py` | Shared cost/duration wording |

Dependencies: Streamlit, requests, pandas, Pillow; pytest for tests. Dataclasses, JSON, SQLite and decimal come from Python's standard library. No ML, chatbot, paid service or additional web framework.

## Weather integration

The [Open-Meteo API](https://open-meteo.com/en/docs) supplies daily low/high temperatures (°C) and precipitation (mm), timezone `Asia/Kathmandu`, for three upcoming days. Connect/read timeouts are 5/15 seconds. Validation covers dates, units, lengths, numeric values and missing fields; missing values are never replaced with zero. No synthetic production fallback exists.

Coordinates were verified through Open-Meteo/GeoNames: Dhunche in Rasuwa (Langtang), Pokhara (Annapurna routes), Namche Bazaar (Everest), and Kathmandu arrival city (Manaslu). These are settlement forecasts, not whole-route or summit conditions. Kathmandu is deliberately labeled only as the arrival city. The selected travel month does not request a long-range forecast. Changing routes hides the previous route's result. Refresh replaces old results, including with an error on failure. The cache lasts 15 minutes but explicit refresh bypasses it. Dates and UTC retrieval timestamps remain visible.

## Testing and troubleshooting

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe scripts/check_live_weather.py
.\.venv\Scripts\python.exe -m pip check
```

Pytest uses isolated databases for favorite/UI tests and synthetic weather fixtures only inside tests. Coverage includes original three-route regressions, six-route profiles, scoring boundaries, ties, monotonicity, large custom weights, validation, SQLite refresh/persistence, images, budgets, navigation and weather failures. The live script makes real requests for each unique location and exits nonzero on failure. The [archived technical development status](docs/final-development-status.md) records the earlier baseline; the dated verification sections below record subsequent local checks. These local automated results do not establish hosted end-to-end functionality.

Earlier development baseline, verified November 20, 2026: **76 tests passed** in a newly installed environment with system packages disabled; `pip check` passed; Streamlit launched and its health endpoint returned HTTP 200. Four real forecast-location checks passed. Desktop and 390-pixel mobile browser checks were also performed.

The polished application subsequently passed **81 tests**; main-branch release verification recorded **81 passed in 22.30 seconds** on December 5, 2026. These are separate historical runs, not conflicting counts. The documentation-maintenance rerun is recorded below.

If weather fails, check internet access and retry; offline features still work. For database errors, check write permissions and close other processes holding locks. For a missing image, the app shows a route-specific placeholder. Reinstall dependencies if Streamlit cannot import. Use a different `--server.port` if the default port is occupied.

## Scope and remaining limitations

This is the approved final application, not a booking service. Prices are approximate single-operator references; no live quotation or group-size pricing engine is included. Landmark charts are not GPS route profiles. Weather remains settlement-level. Budgets require user estimates. Full assistive-technology and real-device testing remains broader than the automated suite. Favorites belong to the server installation and are shared by all its visitors, with no user isolation.

Future improvements: independent route-source cross-checks, richer licensed photo choices, group-size-aware costing, more route-specific verified forecast points, and optional saved budget scenarios. No authentication, ML or itinerary generator is included. The project owner reports successful publication on Streamlit Community Cloud. Public URL reachability and local test evidence are distinguished below; a full hosted interaction audit has not been performed during this documentation cleanup.

## Archived milestone records

The [Deliverable 1 proposal](docs/deliverable-1-proposal.md), [Deliverable 2 status](docs/deliverable-2-status.md), and [final development status](docs/final-development-status.md) are archived milestone records. Their descriptions of incomplete features, uncommitted work, branch state and test results describe the time each record was written, not the current release. They remain unchanged, together with the original screenshots and diagrams.

`main` now contains the final application. The original Deliverable 2 prototype remains accessible in [Git history at 79c0344](https://github.com/aryalankit121/HimalayaIQ/tree/79c0344929c66096d0af9b47b0698a1235ee819c). The development branch and its separate local worktree are retained. Academic presentation/submission materials are left to the project owner.

## Streamlit Community Cloud deployment

**Status:** the project owner reports that the final application is publicly hosted at [himalayaiq.streamlit.app](https://himalayaiq.streamlit.app/). The approved application is on `main`, integrated by fast-forward with commit history preserved. A direct HTTP check during this cleanup returned HTTP 200 and the Streamlit HTML shell; this verifies reachability, not successful execution of every hosted feature. The web research tool could not open the URL. No independent hosted UI, weather or multi-user persistence test is claimed.

### Deploy your own copy

The existing public application is already published. To deploy a separate copy:

1. Sign in yourself at https://share.streamlit.io/ and connect/authorize your GitHub account if prompted.
2. Choose **Create app**, then **Yup, I have an app**.
3. Select your fork/copy of **aryalankit121/HimalayaIQ**, branch **main**, main file **app.py** (the project owner’s deployment uses the original repository).
4. Choose an available App URL for your copy. **himalayaiq** is used by the published project.
5. In **Advanced settings**, select **Python 3.13** to match the tested interpreter. No secrets or API keys are needed. Save and deploy.
6. Inspect build logs, open the resulting URL, and verify all six photos, a recommendation, comparison, budget recalculation and a live forecast. Only then describe it as publicly deployed.

These steps follow the [official deployment instructions](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy). Root `requirements.txt` contains the runtime dependencies; `requirements-dev.txt` adds pytest for local development. See [dependency guidance](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies). Do not add a second competing dependency manager or upload a local virtual environment.

The entry point and configuration are at the repository root and `.streamlit/config.toml`. Images, JSON and styles resolve from Python module locations, independent of Windows drive paths. SQLite initializes automatically in the writable `data/` directory. Generated databases, virtual environments, logs and `.streamlit/secrets.toml` are ignored by Git. No credentials are required in source. Keep Streamlit's default CORS/XSRF protections enabled.

**Public favorites limitation:** the existing SQLite architecture is intentionally unchanged. Every visitor to one deployment shares the same favorites and can add or remove them. Favorites are neither private nor associated with a user account. Community Cloud local storage is not durable: restarts, rebuilds or redeployments may lose favorites. The curated JSON can recreate the catalog, but it cannot restore saved favorites. Treat cloud favorites as a shared demonstration list, not permanent personal storage. This limitation is also displayed on the Favorites screen.

### Historical local polished-build verification — December 5, 2026

- Baseline: 76 tests passed before visual changes. Updated suite: **81 passed**, including all original tests and additional hero, missing-photo, shared-notice and Linux case-sensitive path checks.
- `pip check`: no broken requirements. Streamlit startup and `/_stcore/health`: HTTP 200.
- Real Open-Meteo checks passed for all four distinct locations; Pokhara's forecast also rendered in the browser. UTC timestamps fall on December 6; the local verification date is December 5 in America/New_York.
- Browser review covered Explore/recommendations, Favorites, Compare, Budget and Weather, including a 390-pixel mobile layout with no document horizontal overflow in the comparison view.
- A temporary fresh source copy rendered successfully and initialized a new six-route SQLite catalog without an existing database. The local environment uses Python 3.13.7 with system packages disabled.
- Published Linux x86-64 Python 3.13 or universal wheels were verified for each direct pinned runtime dependency. Case-sensitive asset names and tracked-file hygiene were checked. This historical check was **not** a Linux runtime or actual Community Cloud deployment test. The subsequent publication is owner-reported; it does not turn those local checks into hosted test evidence.
- Recommendation functions, budget calculations, weather client, database/schema, curated dataset and original images are unchanged by this polish pass. Deliverable 1 and Deliverable 2 documents remain preserved.

### Historical main-branch release verification — December 5, 2026

`main` was fast-forwarded from Deliverable 2 (`79c0344`) to the visually approved application (`0aeb3ad`), followed by a README-only release-status update. No application logic changed during finalization. Both historical deliverable documents remain byte-for-byte unchanged, and the development branch/worktree are retained.

Dependencies were synchronized in the original `HimalayaIQ` worktree. The complete suite passed again: **81 passed in 22.30 seconds**, using Python 3.13.7 in `.venv-verify` with system packages disabled. `pip check` reported no broken requirements. The application launched from the main worktree using `.venv`; both `/` and `/_stcore/health` returned HTTP 200. Streamlit AppTest coverage in the full suite verified application execution and interactions. At that release-verification stage, public deployment had not been independently verified; the earlier live-weather and browser results above were not re-run during that Git finalization. See the current deployment status above for the later owner-reported publication.

### Documentation-maintenance verification — December 5, 2026

- Re-ran `.\.venv-verify\Scripts\python.exe -m pytest -q` in the original `HimalayaIQ` worktree: **81 passed in 33.40 seconds** (Python 3.13.7; system packages disabled). This is a new local run, separate from the 22.30-second release verification above.
- A read-only request to `https://himalayaiq.streamlit.app/` returned **HTTP 200**, with the same final URL and a Streamlit HTML shell. The web research tool could not access the page. Hosted interactions, deployment logs, the deployed commit and public multi-user behavior were not independently inspected.
- Only the main README was updated. Historical milestone files, application source, assets, dataset, configuration and tests were preserved. README relative links and Markdown structure were checked.
