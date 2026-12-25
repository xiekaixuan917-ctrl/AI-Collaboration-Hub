"""Advisory report rendering without filesystem or network access."""
def render(result):
    lines = ['# Advisory review report', '', 'Formal approval: NO', f"Reviewers: {result['reviewer_count']}", '', '## Findings']
    if not result['findings']:
        lines.append('No findings reported; this is not proof of safety.')
    for finding in result['findings']:
        lines.extend(['', f"- Severity: {finding['severity']}", f"  Reviewer: {finding['reviewer']}", f"  Finding: {finding['message']}"])
    return '\n'.join(lines) + '\n'
