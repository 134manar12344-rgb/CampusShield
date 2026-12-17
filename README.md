# 🛡️ CampusShield
### Helping Students Verify Digital Opportunities Before They Trust Them.

**CampusShield** is a student-focused cybersecurity project designed to help students identify warning signs in digital opportunities before sharing personal information, clicking suspicious links, or making payments.

It focuses on opportunities such as scholarships, internships, competitions, online courses, fellowships, and volunteering programs.

---

## 1. The Problem

Students regularly search for opportunities online to improve their education, gain experience, and build their careers.

However, not every opportunity advertised online is legitimate.

Fraudulent or misleading offers may imitate real organizations, use suspicious websites, promise unrealistic rewards, create a false sense of urgency, or request sensitive information and application fees.

Many students, especially those with limited cybersecurity awareness, may find it difficult to distinguish legitimate opportunities from suspicious ones.

**The problem is not just phishing. It is the difficulty of evaluating whether a digital opportunity deserves a student's trust.**

## 2. Our Solution

CampusShield provides an accessible first-level assessment of digital opportunities.

Users can submit an opportunity's description, message, or website URL. The platform analyzes the available information, identifies suspicious indicators, and generates an understandable report explaining:

- What suspicious signs were detected.
- Why each indicator matters.
- Which parts of the submitted content triggered a warning.
- What the user should verify before taking action.
- Recommended steps to reduce potential risks.

Our goal is to help students make more informed decisions, not to replace official verification.

## 3. Target Users

CampusShield is designed primarily for:

- University and high-school students.
- Students searching for scholarships and financial aid.
- Applicants looking for internships and training programs.
- Students participating in competitions and fellowships.
- Young people exploring online courses and volunteering opportunities.

## 4. Core Features

### 4.1 Opportunity Text Scanner
Analyzes submitted opportunity descriptions and messages to identify suspicious language patterns, including:

- Unusual urgency and pressure.
- Unrealistic promises or guaranteed rewards.
- Requests for sensitive personal information.
- Unexpected payment or registration fees.
- Suspicious instructions or unusual application requirements.

### 4.2 URL Analyzer
Examines submitted URLs without automatically opening them.

It looks for potentially suspicious characteristics, such as:

- IP addresses used instead of normal domain names.
- Misleading or unusual domain structures.
- Unexpected URL patterns.
- Suspicious use of shortened links.
- Possible impersonation indicators.

### 4.3 Explainable Risk Assessment
Combines detected indicators into a preliminary risk assessment.

Each finding includes an explanation and supporting evidence, helping users understand why a warning was generated.

### 4.4 Trust Report
Generates a structured report containing:

- Overall risk indicator score.
- Risk category.
- Detected warning signs.
- Evidence behind each finding.
- Recommended verification actions.

### 4.5 Verification Recommendations
Provides practical guidance, such as:

- Visit the organization's official website independently.
- Compare the opportunity with information published by the organization.
- Verify the sender's email domain.
- Check whether application fees are officially documented.
- Contact the organization through independently verified contact information.

## 5. How It Works

The expected user journey:

1. **Submit:** The student enters an opportunity description or URL.
2. **Analyze:** CampusShield examines the submitted content.
3. **Detect:** The detection engine identifies relevant warning indicators.
4. **Assess:** The system combines the findings into a preliminary risk assessment.
5. **Explain:** The platform displays the evidence and explains each finding.
6. **Act:** The student receives recommendations for safer verification.

## 6. Risk Assessment Methodology

CampusShield is planned to use a transparent, rule-based assessment engine.

The initial scoring model is divided into four categories:

| Category | Initial Weight |
|---|---:|
| Language Indicators | 25% |
| URL Indicators | 30% |
| Organization Verification | 30% |
| Context Indicators | 15% |
| **Total** | **100%** |

### Risk Categories

The initial proposed score ranges are:

| Score | Category |
|---|---|
| 0–24 | Low Indicators |
| 25–49 | Medium Indicators |
| 50–74 | High Indicators |
| 75–100 | Critical Indicators |

These thresholds are preliminary design choices. They will need testing and calibration against representative examples.

**Important:** A low score does not prove that an opportunity is safe, and a high score does not independently prove fraud. The score represents detected risk indicators, not the probability that an opportunity is fraudulent.

## 7. Technology Stack

The planned technology stack includes:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend web framework |
| HTML | Page structure |
| CSS | Interface styling |
| JavaScript | Frontend interactions |
| SQLite | Local data storage |
| Python Regex | Text pattern analysis |
| urllib.parse | URL parsing |
| Git & GitHub | Version control and collaboration |

Additional tools may be introduced if they provide a clear benefit to the project.

## 8. Planned Architecture

The application is planned around separate modules:

```text
CampusShield/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── backend/
│   ├── routes.py
│   ├── text_analyzer.py
│   ├── url_analyzer.py
│   ├── risk_engine.py
│   ├── organization_checker.py
│   ├── report_generator.py
│   └── validators.py
│
├── frontend/
│   ├── templates/
│   │   ├── index.html
│   │   ├── scanner.html
│   │   └── report.html
│   │
│   └── static/
│       ├── css/
│       ├── js/
│       └── images/
│
├── data/
│   ├── organizations.json
│   └── test_samples.json
│
├── tests/
│   ├── test_text_analyzer.py
│   ├── test_url_analyzer.py
│   ├── test_risk_engine.py
│   └── test_routes.py
│
└── docs/
    ├── architecture.md
    ├── methodology.md
    └── testing.md
```

This is the proposed structure and may change during implementation.

## 9. Privacy and Security Considerations

Security and privacy are important design principles.

CampusShield is intended to:

- Avoid collecting unnecessary personal information.
- Analyze submitted URLs without automatically visiting them in the initial version.
- Avoid storing sensitive submitted content unless necessary and clearly disclosed.
- Validate user inputs.
- Keep risk findings explainable.
- Avoid presenting unverified organizations as officially trusted.
- Clearly communicate the limitations of automated analysis.

## 10. Testing and Evaluation

The project will be tested using different types of examples:

- Legitimate opportunity descriptions.
- Simulated fraudulent opportunity messages.
- Messages containing urgency but representing legitimate opportunities.
- Normal and suspicious URL examples.
- Examples involving misleading organization names or domains.

Evaluation will consider:

- Precision.
- Recall.
- F1-score.
- False Positive Rate.
- False Negative Rate.

The purpose is to assess how reliably the system identifies warning indicators and where its limitations remain.

## 11. Development Roadmap

The planned development stages are:

- [ ] Research the problem and define detection indicators.
- [ ] Build the opportunity text scanner.
- [ ] Implement URL analysis.
- [ ] Develop the explainable risk engine.
- [ ] Generate structured risk reports.
- [ ] Create the frontend interface.
- [ ] Integrate the backend and frontend.
- [ ] Add a curated organization reference directory.
- [ ] Add Arabic and English language support.
- [ ] Implement database storage where appropriate.
- [ ] Test the system using representative examples.
- [ ] Evaluate detection performance.
- [ ] Prepare the final demonstration.

## 12. Future Improvements

Potential future features include:

- Arabic and English analysis.
- A verified organization reference directory with source links.
- Community-submitted opportunity reports.
- QR code destination analysis.
- A dashboard showing common warning indicators.
- AI-assisted explanations in simple language.

These features are planned possibilities, not current capabilities.

## 13. Project Impact

CampusShield aims to improve digital awareness among students and help them approach online opportunities more carefully.

By making suspicious indicators easier to understand, the project seeks to support safer decisions, reduce exposure to misleading offers, and encourage independent verification before students trust an opportunity.

## 14. Project Information

**Project Name:** CampusShield

**Tagline:** Helping Students Verify Digital Opportunities Before They Trust Them.

**Category:** Cybersecurity / Education / Social Good

**Hackathon:** Cosmo Hacks 2026

**Division:** College / University

**Development:** Solo Project

---

## Disclaimer

CampusShield is an educational cybersecurity project that provides preliminary risk assessments based on available indicators.

It does not guarantee that an opportunity is legitimate or fraudulent. Users should independently verify opportunities through official sources before sharing sensitive information or making payments.

---

## References

- [CISA – Recognize and Report Phishing](https://www.cisa.gov/secure-our-world/recognize-and-report-phishing)
- [NIST – Phishing Guidance](https://www.nist.gov/itl/smallbusinesscyber/guidance-topic/phishing)
- [OWASP – Unvalidated Redirects and Forwards](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html)
- [Python – urllib.parse Documentation](https://docs.python.org/3/library/urllib.parse.html)

---

**CampusShield — Think Before You Trust.**
