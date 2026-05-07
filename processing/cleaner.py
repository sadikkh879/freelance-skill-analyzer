def clean_job(job):
    job["title"] = job["title"].lower()
    job["description"] = job["description"].lower()

    # remove duplicates in skills
    job["skills"] = list(set(job["skills"]))

    return job