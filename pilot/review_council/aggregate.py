"""Offline advisory review aggregation; never grants approval."""
SEVERITY = {'info': 0, 'low': 1, 'medium': 2, 'high': 3, 'critical': 4}

def aggregate(reviews):
    """Validate independent reviewers and preserve every reported finding."""
    if not isinstance(reviews, list) or not reviews:
        raise ValueError('at least one review is required')
    seen = set()
    findings = []
    for review in reviews:
        if not isinstance(review, dict):
            raise ValueError('review must be an object')
        reviewer = review.get('reviewer')
        if not isinstance(reviewer, str) or not reviewer.strip():
            raise ValueError('reviewer is required')
        reviewer = reviewer.strip().casefold()
        if reviewer in seen:
            raise ValueError('duplicate reviewer')
        seen.add(reviewer)
        items = review.get('findings')
        if not isinstance(items, list):
            raise ValueError('findings must be a list')
        for item in items:
            if not isinstance(item, dict) or item.get('severity') not in SEVERITY or not isinstance(item.get('message'), str) or not item['message'].strip():
                raise ValueError('invalid finding')
            findings.append({'reviewer': reviewer, 'severity': item['severity'], 'message': item['message']})
    findings.sort(key=lambda f: (-SEVERITY[f['severity']], f['reviewer'], f['message']))
    return {'advisory_only': True, 'formal_approval': False, 'reviewer_count': len(seen), 'findings': findings}
