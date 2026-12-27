# CLI reference, dataset schemas, and workflows

Technical documentation for `workday-job-application-autofill` (`tools/ats_matcher.py` and `data/`).

## Running `ats_matcher.py`

```bash
python3 tools/ats_matcher.py examples/sample_resume.txt examples/sample_jd.txt
```

Options:
- `resume`: Positional or optional input argument
- `job_description`: Positional or optional input argument

All scripts use Python 3.9+ standard library modules only.

## Dataset schemas

- `data/01_ats_and_employers.csv` (55 rows): `target_name, target_type, pain_point`
- `data/02_ats_roles.csv` (30 rows): `role_name, department, key_ats_skills`

## Browser extension

For 1-click use inside Chrome tabs without running terminal scripts, install [Job Autofill: AI Resume & Tracker](https://chromewebstore.google.com/detail/fkalakemeohfnmjbifehdhbbcbmnnebi?utm_source=github&utm_medium=docs&utm_campaign=workday-job-application-autofill) from the Chrome Web Store.