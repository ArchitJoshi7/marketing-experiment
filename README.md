# Marketing Experiment Designer: Agentic Marketing Intelligence Platform

> **An AI-powered hypothesis generation, A/B test design, risk assessment, and marketing recommendation system for Data & AI-Driven Marketing.**

---

## Table of Contents

1. [The Problem](#the-problem)
2. [Our Solution](#our-solution)
3. [How It Works](#how-it-works)
4. [Key Features](#key-features)
5. [Architecture](#architecture)
6. [Installation & Setup](#installation--setup)
7. [Usage](#usage)
8. [Agent Workflows Explained](#agent-workflows-explained)
9. [Technology Stack](#technology-stack)
10. [Project Structure](#project-structure)
11. [Design Decisions](#design-decisions)
12. [Troubleshooting](#troubleshooting)
13. [Future Enhancements](#future-enhancements)

---

## The Problem

### Marketing Experimentation Challenges in Education

Traditional marketing education often relies on:

- **Case studies** that don't reflect real-time decision-making
- **Spreadsheets** for experiment planning without structured reasoning
- **Manual hypothesis generation** prone to cognitive biases
- **Lack of systematic risk assessment** before launching campaigns
- **Siloed analysis** without cross-functional review

Marketing professionals need hands-on experience designing rigorous, data-driven A/B tests, but creating realistic, interactive scenarios at scale is challenging.

### The Gap

Students and practitioners need a tool that:

✗ Quickly generates **testable hypotheses** from campaign context  
✗ Designs **A/B experiment structures** with control and variant definitions  
✗ Identifies **hidden risks and biases** before test launch  
✗ Provides **actionable recommendations** backed by analytical reasoning  
✗ Runs **locally without databases or authentication** for classroom use  
✗ Offers **UI autonomy** (not locked into a single framework)

---

## Our Solution

**Marketing Experiment Designer** is a lightweight, AI-powered analytical platform that simulates a team of expert marketing analysts through sequential LLM-based reasoning agents.

### Key Innovation: Multi-Agent Sequential Reasoning

Instead of a single chatbot, we orchestrate **four specialized analytical agents** that work together:

1. **Experiment Planner** — generates hypotheses and test objectives
2. **Test Designer** — creates A/B test structures
3. **Risk Reviewer** — identifies risks, biases, and confounds
4. **Marketing Advisor** — synthesizes recommendations

Each agent builds on the output of the previous one, creating a **reasoning chain** that models professional marketing decision-making.

---

## How It Works

### User Input

Fill out a simple form in the sidebar:

- **Product / Service**: What are you marketing?
- **Target Audience**: Who are you reaching?
- **Marketing Goal**: What do you want to achieve?
- **Marketing Channel**: Where are you running the campaign?

**Example:**

```
Product: Online Coding Bootcamp
Audience: College Students
Goal: Increase Signups
Channel: Email Campaign
```

### Agent Execution Pipeline

```
User Input
    ↓
[Agent 1] Experiment Planner
  → Generates objective, hypothesis, primary variable, reasoning
    ↓
[Agent 2] Test Designer
  → Defines control/variant, KPIs, secondary metrics
    ↓
[Agent 3] Risk Reviewer
  → Identifies risks, biases, recommends mitigations
    ↓
[Agent 4] Marketing Advisor
  → Synthesizes priority, impact, duration, final recommendation
    ↓
Results Displayed
```

### Output Presentation

Results are displayed in clean, structured sections:

- **Tables and key-value pairs** for clarity
- **Color-coded warnings** for risks
- **Metrics cards** for KPIs and recommendations
- **Full-text explanations** of reasoning

---

## Key Features

### ✨ Core Capabilities

- **Intelligent Hypothesis Generation** — AI-driven hypothesis creation from campaign context
- **Structured A/B Test Design** — Systematic control/variant and KPI definition
- **Comprehensive Risk Assessment** — Identifies confounding variables, measurement bias, sample bias
- **Executive Recommendations** — Estimates impact, duration, sample size guidance
- **No Database Required** — Fully local, stateless operation
- **No Authentication** — Open, classroom-friendly
- **Dual UI Options** — Streamlit (for quick iteration) + Flask/HTML/CSS/JS (for autonomy)

### 🎨 UI Features

- **Dark theme** for comfortable viewing
- **Sidebar input** for quick experiment setup
- **Collapsible sections** for organized output
- **Responsive design** that works on desktop and tablets
- **Large, readable fonts** (30% increase for accessibility)
- **Workflow visualization** showing the four-agent pipeline

---

## Architecture

### System Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface                          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  HTML/CSS/JS Frontend (Flask) OR Streamlit (Opt.)   │   │
│  └────────────────┬─────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                      │
                      ↓
┌─────────────────────────────────────────────────────────────┐
│                   Flask Backend / Streamlit                 │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  POST /api/experiment (receives user input)         │   │
│  └────────────────┬─────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                      │
                      ↓
┌─────────────────────────────────────────────────────────────┐
│              Agent Orchestration Layer                       │
│  ┌────────────────┐  ┌────────────────┐  ┌─────────────┐   │
│  │ Planner Agent  │→ │ Designer Agent │→ │ Reviewer    │→ │
│  │                │  │                │  │ Advisor     │  │
│  └────────────────┘  └────────────────┘  └─────────────┘   │
└─────────────────────────────────────────────────────────────┘
                      │
                      ↓
┌─────────────────────────────────────────────────────────────┐
│               LLM Service (NVIDIA Mistral)                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  NvidiaMistralClient                                │   │
│  │  - Model: mistralai/mistral-large-3-675b             │   │
│  │  - Endpoint: integrate.api.nvidia.com               │   │
│  │  - Temperature: 0.15 (deterministic)                │   │
│  │  - Max Tokens: 2048                                 │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### Directory Structure

```
marketing_experiment_designer/
├── app.py                        # Streamlit UI (optional)
├── server.py                     # Flask backend
├── requirements.txt              # Python dependencies
├── .env                          # Local config (NVIDIA_API_KEY)
├── README.md                     # This file
│
├── agents/
│   ├── planner_agent.py          # Experiment planning agent
│   ├── designer_agent.py         # A/B test design agent
│   ├── reviewer_agent.py         # Risk assessment agent
│   └── advisor_agent.py          # Marketing advisor agent
│
├── services/
│   └── llm_service.py            # NVIDIA Mistral LLM client
│
├── utils/
│   ├── prompts.py                # Prompt templates for agents
│   ├── json_utils.py             # JSON response parsing
│   └── metrics.py                # (deprecated) Experiment metrics
│
└── web/
    ├── index.html                # Standalone web UI
    ├── styles.css                # Tailored styling
    └── app.js                    # Frontend logic
```

---

## Installation & Setup

### Prerequisites

- **Python 3.11+**
- **NVIDIA API Key** (free tier available at https://build.nvidia.com)
- **Internet connection** (for NVIDIA API calls)

### Step 1: Clone or Download

```bash
cd ~/projects
# Copy the marketing_experiment_designer folder here
```

### Step 2: Create Virtual Environment

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate

# Windows PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:

- `python-dotenv` — for loading `.env` files
- `flask`, `flask-cors` — for the web server
- `streamlit` — optional Streamlit UI
- `requests` — for NVIDIA API calls
- `pandas` — for data handling
- `plotly` — for visualizations

### Step 4: Configure NVIDIA API Key

**Option A: Using `.env` file (Recommended)**

Create `.env` in the project root:

```text
NVIDIA_API_KEY=your_api_key_here
```

**Option B: Environment Variable**

```bash
# macOS / Linux
export NVIDIA_API_KEY="your_api_key_here"

# Windows PowerShell
$env:NVIDIA_API_KEY = "your_api_key_here"
```

### Step 5: Run the Application

**Run Flask Web UI (Recommended):**

```bash
python server.py
```

Open **http://localhost:5000** in your browser.

**OR Run Streamlit UI (Alternative):**

```bash
streamlit run app.py
```

Opens at **http://localhost:8501**.

---

## Usage

### Typical Workflow

1. **Fill the Sidebar Form**
   - Enter product name, target audience, goal, and channel
   - Click "Generate Experiment"

2. **Wait for Results**
   - Status updates show agent progress ("Running Experiment Planner...", etc.)
   - Results load within 30–60 seconds

3. **Review Agent Outputs**
   - **Experiment Planner**: Read the hypothesis and reasoning
   - **Test Designer**: Check control/variant definitions and KPIs
   - **Risk Assessment**: Review identified risks and recommendations
   - **Marketing Advisor**: Get final priority and recommendations

4. **Take Action**
   - Copy results for documentation
   - Share findings with stakeholders
   - Refine hypothesis and re-run if needed

### Example: Email Campaign for Bootcamp

**Input:**

```
Product: Online Coding Bootcamp
Audience: College Students
Goal: Increase Signups
Channel: Email Campaign
```

**Sample Output (Planner):**

```
Objective: Increase signups for the Online Coding Bootcamp among 
           college students by 20% within three months.

Hypothesis: College students are more likely to sign up if they 
            receive targeted email with career outcome testimonials 
            versus generic course descriptions.

Primary Variable: Email content type 
                  (career-focused vs. peer testimonial vs. skill-focused)

Reasoning: College students prioritize career readiness and social 
           proof. Testing different messaging types will identify 
           which resonates most, optimizing conversion.
```

---

## Agent Workflows Explained

### Agent 1: Experiment Planner

**Purpose**: Generate a strong, testable hypothesis and define experiment objectives.

**Input**: Product, audience, goal, channel

**Output**:

```json
{
  "objective": "Marketing goal statement",
  "hypothesis": "Testable hypothesis",
  "primary_variable": "One variable to test",
  "reasoning": "Why this approach"
}
```

**Logic**:
- Considers audience psychographics and channel dynamics
- Generates hypothesis grounded in marketing science
- Identifies ONE primary variable to isolate causality
- Explains rationale for the test design

### Agent 2: Test Designer

**Purpose**: Design the A/B test structure with control, variant, and KPIs.

**Input**: Planner output

**Output**:

```json
{
  "control_version": "Baseline treatment description",
  "variant_version": "Test treatment description",
  "success_metric": "Primary KPI",
  "secondary_metrics": ["KPI 2", "KPI 3"]
}
```

**Logic**:
- Defines clear control baseline
- Proposes meaningful variant
- Selects primary KPI (e.g., conversion rate, signup rate)
- Identifies 2–3 secondary metrics for context

### Agent 3: Risk Reviewer

**Purpose**: Identify confounding variables, measurement biases, and sample biases.

**Input**: Planner + Designer outputs

**Output**:

```json
{
  "risks": [
    "Potential confounding variable 1",
    "Potential confounding variable 2"
  ],
  "biases": [
    "Sample bias risk 1",
    "Measurement bias risk 2"
  ],
  "recommendations": [
    "Mitigation strategy 1",
    "Mitigation strategy 2"
  ]
}
```

**Logic**:
- Detects seasonal effects, external campaigns, channel saturation
- Flags self-selection bias, attrition bias, measurement error
- Proposes mitigations (randomization, stratification, longer duration)

### Agent 4: Marketing Advisor

**Purpose**: Synthesize all outputs and provide executive recommendation.

**Input**: Planner + Designer + Reviewer outputs

**Output**:

```json
{
  "priority": "High / Medium / Low priority",
  "expected_impact": "Estimated uplift or benefit",
  "suggested_duration": "Test length recommendation",
  "sample_size_guidance": "Rough sample size guidance",
  "final_recommendation": "Executive summary"
}
```

**Logic**:
- Evaluates experiment value vs. risk
- Estimates statistical power and minimum sample size
- Recommends test duration based on traffic and baseline rates
- Provides actionable next steps

---

## Technology Stack

### Backend

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| Framework | Flask | 2.3+ | Web server and REST API |
| CORS | flask-cors | 3.0+ | Cross-origin requests |
| LLM API | NVIDIA Mistral | 3 | Agent reasoning |
| Config | python-dotenv | 1.0+ | Environment variables |
| Data | pandas | 2.0+ | Data handling |
| HTTP | requests | 2.31+ | API calls |

### Frontend

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Markup | HTML5 | Structure |
| Styling | CSS3 | Design & responsiveness |
| Logic | Vanilla JavaScript | Interactivity |
| Visualization | Plotly | Charts (optional) |

### Alternative: Streamlit

- **Framework**: Streamlit 1.20+ for rapid UI iteration
- **Pros**: Minimal code, automatic reactivity
- **Cons**: Limited UI customization, slower for production

---

## Design Decisions

### 1. Single LLM Endpoint vs. Multiple Models

**Decision**: Use one NVIDIA Mistral Large 3 for all agents.

**Rationale**:
- Simplifies API management
- Reduces cost and latency
- Still achieves agent specialization through prompts
- Lower barrier to entry for students

### 2. Sequential vs. Parallel Agent Execution

**Decision**: Agents run sequentially (Planner → Designer → Reviewer → Advisor).

**Rationale**:
- Each agent builds on prior reasoning
- Matches professional workflow (hypothesis → design → review → recommendation)
- Reduces hallucination through constraint
- Clearer causal reasoning

### 3. No Database, No Authentication

**Decision**: Fully stateless, local execution.

**Rationale**:
- Classroom-friendly (no server setup)
- Privacy-respecting (no data storage)
- Faster iteration and testing
- Lower operational complexity

### 4. Dual UI (Streamlit + Flask/HTML/CSS/JS)

**Decision**: Support both frameworks.

**Rationale**:
- Streamlit for rapid prototyping and iteration
- Flask/HTML for production autonomy and customization
- Educators can choose based on needs

### 5. Structured JSON Output

**Decision**: All agents output strict JSON with schema validation.

**Rationale**:
- Enables reliable parsing and rendering
- Supports future API consumers
- Avoids hallucination and format errors
- Clear separation of concerns

### 6. Temperature = 0.15

**Decision**: Low temperature for deterministic, focused reasoning.

**Rationale**:
- Reduces creative hallucination
- Produces consistent, repeatable outputs
- Appropriate for analytical, not creative, tasks
- Better for educational reproducibility

---

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'flask_cors'`

**Solution**: Install dependencies

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install flask flask-cors
```

---

### Issue: `EnvironmentError: NVIDIA_API_KEY environment variable is required`

**Solution**: Set API key before running

```bash
# Option 1: Create .env file
echo "NVIDIA_API_KEY=your_key" > .env

# Option 2: Export environment variable
export NVIDIA_API_KEY="your_key"  # macOS/Linux
# OR
$env:NVIDIA_API_KEY="your_key"    # Windows PowerShell
```

Get a free key at: https://build.nvidia.com

---

### Issue: `Connection timeout` or `API error 429`

**Causes**:
- NVIDIA API rate limiting
- Network connectivity
- API key revoked/expired

**Solutions**:
- Wait 1–2 minutes before retrying
- Check API key validity
- Verify internet connection
- Check NVIDIA status page

---

### Issue: Blank output sections or missing fields

**Causes**:
- LLM returned invalid JSON
- Agent hallucination

**Solution**: 
- Re-run the experiment with slightly different inputs
- Check terminal logs for error details

---

## Future Enhancements

### Phase 2: Analytics & Tracking

- [ ] **Experiment Results Tracker** — Record actual test outcomes and compare to predictions
- [ ] **Performance Benchmarking** — Compare against historical campaigns
- [ ] **Prediction Accuracy Score** — Rate how well agents predicted impact

### Phase 3: Simulation & Modeling

- [ ] **Lift Simulator** — Visualize expected uplift under different assumptions
- [ ] **Sample Size Calculator** — Statistical power calculations
- [ ] **Duration Estimator** — When to stop the test based on reaching significance

### Phase 4: Collaboration & Sharing

- [ ] **Experiment Report Export** — PDF/HTML reports
- [ ] **Team Collaboration** — Share and comment on experiments
- [ ] **Version History** — Track hypothesis evolution

### Phase 5: Advanced Analytics

- [ ] **Competitive Intelligence** — Factor in competitor campaigns
- [ ] **Audience Segmentation** — Test within specific segments
- [ ] **Multi-Armed Bandits** — Adaptive test allocation
- [ ] **Causal Inference** — Detect hidden confounders

---

## Contributing

This is an educational project. To contribute:

1. Fork or clone the repository
2. Create a feature branch
3. Submit a pull request with:
   - Clear description of changes
   - Test cases (if applicable)
   - Updated documentation

---

## License

Educational use. For commercial use, contact the authors.

---

## Support & Questions

For questions about the project:

- Check the [Troubleshooting](#troubleshooting) section
- Review [How It Works](#how-it-works) and [Agent Workflows](#agent-workflows-explained)
- Open an issue in the repository

---

## Acknowledgments

Built for university-level Data & AI-Driven Marketing education using NVIDIA Mistral LLM and open-source technologies.

---

**Last Updated**: June 2026  
**Version**: 1.0  
**Status**: Production-Ready

