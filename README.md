# AI Care Planning System - Phases 12-16

Comprehensive care planning workflow for complex patients using AI-powered diagnostic synthesis, risk stratification, clinical decision support, care team assembly, and care plan creation.

## Features

### Phase 12: Diagnostic Synthesis
- Consolidates diagnostic findings from prior phases
- Identifies primary diagnosis and differentials
- Maps disease interactions and comorbidities
- Calculates complexity scores
- Generates diagnostic confidence metrics

### Phase 13: Risk Stratification
- Applies 8 clinical risk models
- Quantifies patient risk across multiple domains
- Identifies high-risk areas requiring intervention
- Recommends specific risk mitigation strategies

### Phase 14: Clinical Decision Support
- Assesses compliance with clinical guidelines
- Evaluates guideline adherence across 4+ domains
- Identifies gaps and optimization opportunities
- Provides evidence-based recommendations

### Phase 15: Care Team Assembly
- Recommends optimal multidisciplinary team composition
- Defines roles and responsibilities
- Establishes team coordination protocols
- Estimates care costs and resource needs

### Phase 16: Care Plan Creation
- Generates problem-focused care plan
- Documents specific interventions and monitoring
- Creates personalized follow-up schedule
- Includes patient education topics

## Project Structure

```
Patient_centric_chatbot_phases_12_16/
├── patient.json                          # Patient clinical data
├── requirements.txt                      # Python dependencies
├── .env.example                          # Environment variables template
├── run.py                                # Entry point
├── README.md                             # This file
├── logs/                                 # Application logs
└── patient-care-agent/
    ├── app.py                            # Streamlit application
    ├── llm.py                            # LLM integration
    ├── prompts.py                        # Phase prompts and instructions
    ├── list_models.py                    # Available models listing
    ├── storage.py                        # State persistence
    ├── backend/
    │   ├── enums.py                      # Phase and status enumerations
    │   ├── state.py                      # Workflow state management
    │   ├── models.py                     # Data models
    │   ├── logging.py                    # Logging configuration
    │   ├── phase_base.py                 # Base agent class
    │   ├── phase12.py                    # Diagnostic synthesis agent
    │   ├── phase13.py                    # Risk stratification agent
    │   ├── phase14.py                    # Clinical decision support agent
    │   ├── phase15.py                    # Care team assembly agent
    │   ├── phase16.py                    # Care plan creation agent
    │   ├── patient_repository.py         # Patient data access
    │   ├── pdf_processor.py              # Document processing
    │   ├── llm_stub.py                   # LLM stub for testing
    │   └── graph.py                      # LangGraph integration
    ├── ui/
    │   ├── shared.py                     # Shared UI components
    │   ├── phase12_Ui.py                 # Phase 12 UI
    │   ├── phase13_Ui.py                 # Phase 13 UI
    │   ├── phase14_Ui.py                 # Phase 14 UI
    │   ├── phase15_Ui.py                 # Phase 15 UI
    │   └── phase16_Ui.py                 # Phase 16 UI
    └── logs/                             # Phase-specific logs
```

## Installation

### Prerequisites
- Python 3.8+
- Streamlit
- Google Gemini API key

### Setup

1. **Clone or download the project:**
   ```bash
   cd Patient_centric_chatbot_phases_12_16
   ```

2. **Create a Python virtual environment:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   # or
   source venv/bin/activate      # On macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env and add your Google Gemini API key
   ```

## Usage

### Run the Application

```bash
python run.py
```

This will start the Streamlit application on `http://localhost:8501/`

### Direct Streamlit Command

```bash
streamlit run patient-care-agent/app.py
```

### List Available Models

```bash
python patient-care-agent/list_models.py
```

## Default Patient

The system comes pre-configured with **Mogli Patel**, a 62-year-old male with:
- Heart Failure with Reduced Ejection Fraction (EF 38%)
- Recent Post-ischemic Stroke (Left MCA territory)
- Chronic Kidney Disease Stage 3B (eGFR 35)
- Type 2 Diabetes Mellitus (A1c 7.2%)
- Paroxysmal Atrial Fibrillation

**Complexity Profile:** HIGH (85/100)
- 4 affected organ systems
- 4 critical disease interactions
- Multiple high-risk areas

## Workflow Progression

```
Phase 12: Diagnostic Synthesis (5-10 seconds)
   ↓
Phase 13: Risk Stratification (10-15 seconds)
   ↓
Phase 14: Clinical Decision Support (5-8 seconds)
   ↓
Phase 15: Care Team Assembly (3-5 seconds)
   ↓
Phase 16: Care Plan Creation (5-7 seconds)
   ↓
COMPLETED (Total: 30-45 seconds)
```

## Key Outputs

### Phase 12 Output
```json
{
  "primary_diagnosis": "Multi-morbid chronic disease: HFrEF, Post-ischemic stroke, CKD Stage 3B, Type 2 DM",
  "diagnostic_confidence": 95,
  "complexity_category": "High",
  "affected_systems": 4,
  "disease_interactions": 4
}
```

### Phase 13 Output
- 8 risk models with individual scores
- Overall risk stratification: HIGH
- Top 3 risks identified with specific recommendations

### Phase 14 Output
- Guideline compliance assessment (4 major guidelines)
- Average compliance: 97.5%
- Critical alerts and optimization opportunities

### Phase 15 Output
- 11-member multidisciplinary care team
- Team lead: Cardiologist (Dr. Sarah Chen)
- Estimated monthly cost: $8,600
- Coordination protocols

### Phase 16 Output
- 5-problem care plan
- 47 specific action items
- Personalized follow-up schedule
- Patient education topics
- Medication summary with rationale

## Care Team Composition

1. **Cardiologist** (Team Lead) - HF Management
2. **Nephrologist** - CKD Management
3. **Neurologist** - Stroke Recovery
4. **Endocrinologist** - Diabetes Optimization
5. **Primary Care Physician** - Overall Coordination
6. **Nurse Navigator** - Patient Advocacy
7. **Care Coordinator** - System Navigation
8. **Registered Dietitian** - Medical Nutrition
9. **Physical Therapist** - Fall Prevention
10. **Clinical Pharmacist** - Medication Management
11. **Social Worker** - Psychosocial Support

## Configuration

### Environment Variables

Create a `.env` file with:

```
GOOGLE_API_KEY=your_key_here
GEMINI_MODEL=gemini-1.5-pro
LLM_TEMPERATURE=0.3
MAX_TOKENS=1000
```

### Modifying Patient Data

Edit `patient.json` to update patient information:
- Demographics
- Lab results
- Imaging studies
- Medications
- Medical history

## API Integration

The system uses the **Google Gemini API** for LLM capabilities:

1. Create an API key at [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Add to `.env` file: `GOOGLE_API_KEY=your_key`
3. Recommended model: `gemini-1.5-pro` (best for medical analysis)

## Troubleshooting

### "GOOGLE_API_KEY not found"
- Check `.env` file exists in project root
- Ensure API key is correctly set
- Restart the application

### Streamlit Connection Issues
- Verify port 8501 is not in use
- Clear browser cache
- Try `streamlit run` with `--logger.level=debug`

### State Persistence Issues
- Check `logs/` and `patient-care-agent/data/` directories exist
- Ensure write permissions in working directory
- Clear session cookies if needed

## Development

### Adding a New Phase

1. Create `phase17.py` in `backend/`
2. Extend `PhaseAgent` base class
3. Create `phase17_Ui.py` in `ui/`
4. Update `enums.py` with new phase
5. Update `app.py` to route to new phase
6. Add phase prompt to `prompts.py`

### Testing Phases

```python
from patient_care_agent.backend.phase12 import Phase12DiagnosticSynthesisAgent
from patient_care_agent.backend.state import WorkflowState

state = WorkflowState()
agent = Phase12DiagnosticSynthesisAgent(state)
result = agent.process_input("Synthesize diagnostic findings")
print(result)
```

## Performance Metrics

- **Phase 12:** 95% diagnostic confidence
- **Phase 13:** 8 risk models, overall HIGH risk
- **Phase 14:** 97.5% guideline compliance
- **Phase 15:** 11-member team, $8.6k/month cost
- **Phase 16:** 5-problem plan, 47 action items

## Logging

Logs are saved to `logs/patient_care_workflow.log`:
- Application logs
- Phase execution logs
- Error tracking
- User interaction history

## License

Proprietary - Medical Care Planning System

## Support

For issues or questions, review:
- Specification: `MOGLI-PATEL-PHASES-12-16-SPECIFICATION.md`
- Quick Reference: `MOGLI-PATEL-QUICK-REFERENCE.md`
- AI Prompts: `PHASE-12-16-AI-PROMPTS.md`

---

**Last Updated:** March 6, 2026
**Version:** 1.0.0
**Status:** Production Ready
