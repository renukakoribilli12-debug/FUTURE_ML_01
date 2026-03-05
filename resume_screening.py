skills = ["Python","Machine Learning","SQL","Java"]

resume = "I have experience in Python and SQL databases"

found_skills = []

for skill in skills:
    if skill.lower() in resume.lower():
        found_skills.append(skill)

print("Skills Found:", found_skills)

job_requirements = ["Python","Machine Learning"]

match_score = len(set(found_skills) & set(job_requirements))

print("Match Score:", match_score)