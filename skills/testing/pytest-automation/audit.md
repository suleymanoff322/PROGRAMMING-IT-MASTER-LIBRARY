# Audit: pytest Automation Engineering

- Origin: Original repository-authored skill.
- Scope: Python testing with pytest and CI integration.
- Safety review: No unsafe execution or credential handling guidance.
- Risk notes: Tests may modify data or call external services if poorly isolated.
- Required controls: Disposable test data, opt-in network tests, secret isolation, and CI privilege boundaries.
- External execution: No tests are executed by this skill.
- Status: Draft; align versions and plugin usage with the project's supported environment.
