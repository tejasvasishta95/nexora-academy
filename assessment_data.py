"""
Mock quizzes and unit tests for each demo course.
Each question: (question, [options], index_of_correct_option)
"""

ASSESSMENTS = {
    "New Employee Induction": {
        "mock": [
            ("In which year was Nexora Technologies founded?", ["2014", "2010", "2018", "2020"], 0),
            ("In which city was Nexora founded?", ["Pune", "Mumbai", "Chennai", "Delhi"], 0),
            ("How many company holidays do employees get each year?", ["10", "5", "15", "24"], 0),
            ("What is the yearly group medical insurance cover?", ["₹5,00,000", "₹1,00,000", "₹10,00,000", "₹50,000"], 0),
            ("How much paid learning time does every employee get per year?", ["40 hours", "10 hours", "100 hours", "None"], 0),
        ],
        "test": [
            ("Who approves your leave request?", ["Your reporting manager", "The CEO", "The IT helpdesk", "The payroll team"], 0),
            ("What does the Employee Assistance Programme offer?", ["Confidential counselling 24×7", "Free lunches", "Travel bookings", "Laptop repairs"], 0),
            ("What is the typical IT response time for standard requests?", ["4 working hours", "1 week", "10 minutes", "2 days"], 0),
            ("What should you do in days 61–90?", ["Deliver independently and complete your probation review", "Only shadow colleagues", "Skip giving feedback", "Choose a new team"], 0),
            ("What does the value 'Customer First' mean?", ["We measure success by customer outcomes", "We ship as many features as possible", "We agree to every discount", "We avoid customer calls"], 0),
        ],
    },
    "POSH Awareness & Workplace Conduct": {
        "mock": [
            ("In which year was the POSH Act passed?", ["2013", "2005", "2019", "1999"], 0),
            ("What does 'IC' stand for under the POSH Act?", ["Internal Committee", "Inquiry Council", "Internal Compliance", "Industrial Court"], 0),
            ("Who heads Nexora's Internal Committee?", ["A senior woman employee", "The CEO", "An external lawyer only", "Any manager"], 0),
            ("The IC's external member comes from:", ["An NGO or legal background", "A competitor", "The police", "The media"], 0),
            ("Which of these is sexual harassment?", ["Sexually coloured remarks", "Assigning a deadline", "Giving project feedback", "Declining a meeting"], 0),
        ],
        "test": [
            ("Within how many days must the employer act on the IC's recommendations?", ["60 days", "7 days", "1 year", "There is no limit"], 0),
            ("By how much can the IC extend the time to file a complaint?", ["Another three months", "One week", "One year", "It cannot be extended"], 0),
            ("During an inquiry, the complainant's identity is:", ["Kept confidential", "Shared on the intranet", "Announced to the team", "Shared with all managers"], 0),
            ("What is a good bystander response?", ["Interrupt and support the affected colleague", "Ignore it", "Record it and post online", "Laugh it off"], 0),
            ("How should a complaint be submitted?", ["In writing to the IC", "Verbally to a friend", "On social media", "To a client"], 0),
        ],
    },
    "Information Security Awareness": {
        "mock": [
            ("Which shortcut locks a Windows screen?", ["Windows + L", "Ctrl + C", "Alt + F4", "Windows + D"], 0),
            ("What does MFA stand for?", ["Multi-factor authentication", "Main file access", "Manual firewall audit", "Multi-format archive"], 0),
            ("Which is Nexora's most sensitive data class?", ["Restricted", "Public", "Internal", "Confidential"], 0),
            ("Which is a phishing red flag?", ["An urgent request to bypass normal process", "A meeting you scheduled", "A calendar invite you created", "The company newsletter"], 0),
            ("Where should you never leave your laptop?", ["In a vehicle", "In a locked office drawer", "At your desk while working", "In your bag while you carry it"], 0),
        ],
        "test": [
            ("Should you reuse your work password on other websites?", ["No, never", "Yes, it is easier", "Only on social media", "Only for banking"], 0),
            ("Printed confidential documents should be:", ["Locked away", "Left on your desk", "Thrown in the regular bin", "Pinned to a notice board"], 0),
            ("This course is mandatory for which certification?", ["ISO 27001", "ISO 9001", "CMMI", "Six Sigma"], 0),
            ("In a security incident, what matters most?", ["Reporting quickly", "Finding who to blame", "Hiding it", "Waiting to see what happens"], 0),
            ("What is social engineering?", ["Manipulating people into revealing information", "A type of firewall", "Network cabling", "A code review practice"], 0),
        ],
    },
    "Data Privacy Essentials: DPDP Act 2023": {
        "mock": [
            ("In which year was the DPDP Act passed?", ["2023", "2019", "2000", "2013"], 0),
            ("Who decides why and how personal data is processed?", ["Data Fiduciary", "Data Principal", "Data Subject", "Data Auditor"], 0),
            ("What does DPDP stand for?", ["Digital Personal Data Protection", "Data Privacy and Disclosure Policy", "Digital Public Data Portal", "Data Protection and Disclosure Process"], 0),
            ("Whom can a Data Principal nominate?", ["Another person to exercise their rights", "Only their employer", "Nobody", "The Data Protection Board"], 0),
            ("Personal data may be processed only for:", ["A lawful purpose", "Any purpose", "Marketing only", "Research only"], 0),
        ],
        "test": [
            ("Which is a right of a Data Principal?", ["Correction and erasure of their data", "Selling other people's data", "Free cloud storage", "Unlimited compensation"], 0),
            ("Maximum penalty for failing to take reasonable security safeguards:", ["Up to ₹250 crore", "Up to ₹5 crore", "Up to ₹50 lakh", "Up to ₹1,000 crore"], 0),
            ("Consent under the Act must be:", ["Free, specific, informed and unambiguous", "Assumed by default", "Bundled with terms of service", "Verbal only"], 0),
            ("The Data Protection Board enforces the law of which country?", ["India", "The EU", "The USA", "Singapore"], 0),
            ("Grievance redressal under the DPDP Act is:", ["A right of the Data Principal", "Optional for everyone", "Only for employees", "Not covered by the Act"], 0),
        ],
    },
    "Consultative Selling Fundamentals": {
        "mock": [
            ("Discovery calls should mostly use:", ["Open questions", "Yes/no questions", "Product demos", "Price lists"], 0),
            ("In BANT, what does 'A' stand for?", ["Authority", "Account", "Agreement", "Action"], 0),
            ("An opportunity missing two or more BANT elements is:", ["Unlikely to close this quarter", "Certain to close", "Best discounted", "Escalated to the CEO"], 0),
            ("What do customers really buy?", ["Better outcomes", "Features", "Logos", "Contracts"], 0),
            ("A strong value story should:", ["Link capabilities to the customer's pain and quantify impact", "List every feature", "Focus on competitors", "Avoid numbers"], 0),
        ],
        "test": [
            ("After answering an objection you should:", ["Confirm it is resolved", "Move on immediately", "Offer a discount", "End the call"], 0),
            ("The second step in handling an objection is to:", ["Ask a clarifying question", "Offer a discount", "Ignore it", "Hang up"], 0),
            ("Impact should be quantified in terms of:", ["Time or money saved", "Number of features", "Pages of documentation", "Office size"], 0),
            ("In BANT, what does 'T' stand for?", ["Timeline", "Technology", "Team", "Target"], 0),
            ("Consultative selling is mainly about:", ["Solving customer problems", "Pitching features hard", "Offering the lowest price", "Cold calling only"], 0),
        ],
    },
    "Leadership Essentials for New Managers": {
        "mock": [
            ("In the SBI model, what does 'S' stand for?", ["Situation", "Strategy", "Strength", "Summary"], 0),
            ("How long should a one-on-one usually be?", ["30 minutes", "5 minutes", "3 hours", "A full day"], 0),
            ("How often should one-on-ones happen?", ["Every week or fortnight", "Once a year", "Never", "Once a quarter"], 0),
            ("SBI keeps feedback:", ["Factual and actionable", "Vague", "Personal", "Anonymous"], 0),
            ("A manager's main job in a one-on-one is to:", ["Listen, coach and remove blockers", "Give status updates", "Only assign new tasks", "Review code"], 0),
        ],
        "test": [
            ("When delegating, what should you agree on?", ["What success looks like, authority level and check-ins", "Only the deadline", "Nothing", "Only the budget"], 0),
            ("In the SBI model, what does 'B' stand for?", ["Behaviour", "Benefit", "Budget", "Balance"], 0),
            ("SBI feedback can be used for:", ["Both positive and constructive feedback", "Only criticism", "Only praise", "Salary negotiation"], 0),
            ("The skills that made you a great individual contributor are:", ["Necessary but not sufficient", "Irrelevant", "All you need", "Harmful"], 0),
            ("Good delegation means delegating:", ["The outcome, not just the task", "Only boring tasks", "Nothing", "Everything without context"], 0),
        ],
    },
    "Python for Data Analysis": {
        "mock": [
            ("How do you install pandas?", ["pip install pandas", "npm install pandas", "apt get pandas", "python pandas"], 0),
            ("Which method shows the first rows of a DataFrame?", ["df.head()", "df.first()", "df.top()", "df.start()"], 0),
            ("Which method shows column types and non-null counts?", ["df.info()", "df.types()", "df.meta()", "df.columns_info()"], 0),
            ("Which tool does the course recommend working in?", ["Jupyter notebooks", "Excel macros", "Notepad", "PowerPoint"], 0),
            ("Which Python version does the course ask you to install?", ["3.12 or later", "2.7", "3.6", "3.0"], 0),
        ],
        "test": [
            ("Which method fills missing values?", ["fillna()", "dropna()", "fixna()", "replace_missing()"], 0),
            ("Which method changes a column's data type?", ["astype()", "totype()", "convert()", "cast()"], 0),
            ("Which method applies several aggregations at once?", ["agg()", "multi()", "aggregate_all()", "groupsum()"], 0),
            ("How do you draw a quick bar chart from a DataFrame?", ["df.plot(kind='bar')", "df.bar_chart()", "plt.bars(df)", "df.chart('bar')"], 0),
            ("Which method removes rows with missing values?", ["dropna()", "fillna()", "removena()", "delete_missing()"], 0),
        ],
    },
    "Customer Service Excellence": {
        "mock": [
            ("What is Nexora's first-response SLA?", ["4 business hours", "5 minutes", "3 days", "1 week"], 0),
            ("Within what time must P1 issues be resolved?", ["24 hours", "4 hours", "1 week", "1 month"], 0),
            ("A written reply should start with:", ["The answer", "A long apology", "Company history", "A long greeting"], 0),
            ("During de-escalation you should:", ["Stay calm and let the customer finish", "Interrupt them", "Argue the point", "Transfer the call immediately"], 0),
            ("Which is an example of empathy?", ["Acknowledging the impact on their month-end close", "Saying 'that's not my job'", "Ignoring their tone", "Sending only a link"], 0),
        ],
        "test": [
            ("When should you escalate an issue?", ["Early, if you cannot resolve it within SLA", "Never", "After the third complaint", "Only on Fridays"], 0),
            ("Why summarise the issue back to the customer?", ["It shows you understood", "It wastes time", "It is a legal requirement", "To end the call faster"], 0),
            ("A reply should end with:", ["A clear next action and timeline", "A joke", "Nothing", "Only a survey link"], 0),
            ("Which formatting makes replies clearer?", ["Short paragraphs and numbered steps", "One long paragraph", "ALL CAPS", "No punctuation"], 0),
            ("Every customer interaction shapes:", ["How customers feel about Nexora", "Only the ticket count", "Nothing important", "Only the product roadmap"], 0),
        ],
    },
}
