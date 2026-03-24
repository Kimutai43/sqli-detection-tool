from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(results, filename="report.pdf"):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    content = []

    # 🔥 FIX: Access only SQL results
    sqli_results = results.get("sqli", [])

    content.append(Paragraph("<b>SQL Injection Results</b><br/><br/>", styles["Normal"]))

    for r in sqli_results:
        text = f"""
        Endpoint: {r['endpoint']}<br/>
        Payload: {r['payload']}<br/>
        Severity: {r['severity']}<br/>
        Response Time: {r.get('response_time', 0)} sec<br/><br/>
        """
        content.append(Paragraph(text, styles["Normal"]))

    # 🔥 ADD OTHER RESULTS
    content.append(Paragraph("<br/><b>Other Findings</b><br/><br/>", styles["Normal"]))

    content.append(Paragraph(
        f"Session Vulnerable: {results.get('session', {}).get('session_vulnerable')}<br/>",
        styles["Normal"]
    ))

    content.append(Paragraph(
        f"WAF Detected: {results.get('waf')}<br/>",
        styles["Normal"]
    ))

    content.append(Paragraph(
        f"Bruteforce Status: {results.get('bruteforce', {}).get('status')}<br/>",
        styles["Normal"]
    ))

    content.append(Paragraph(
        f"<br/><b>Risk Score: {results.get('risk_score')}/10</b>",
        styles["Normal"]
    ))

    doc.build(content)

    return filename