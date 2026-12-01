"""Demo course content for Nexora Academy (fictional company)."""

COURSES = [{'title': 'New Employee Induction',
  'category': 'Onboarding',
  'cover': 'course-induction.jpg',
  'instructor': 0,
  'certificate': 0,
  'mandatory': 1,
  'level': 'Beginner',
  'intro': "Everything a new Nexorian needs in week one: our story, values, policies and the tools you'll "
           'use every day.',
  'description': '<p>Welcome to Nexora Technologies! This induction programme introduces you to the company, '
                 "how we work, the policies that apply to everyone, and the systems you'll need from day "
                 'one.</p><p>By the end of this course you will know who to go to for what, how to raise IT '
                 'and HR requests, and what is expected of you in your first 90 days.</p>',
  'lessons': [{'module': 'Welcome to Nexora',
               'title': 'Our Story and Mission',
               'content': '<p>Nexora Technologies was founded in 2014 in Pune with a simple goal: help '
                          'mid-sized manufacturers run their operations on modern, affordable software. '
                          'Today we serve more than 400 customers across India and South-East Asia.</p>\n'
                          '<h3>Our Mission</h3>\n'
                          '<p>To make enterprise-grade software simple enough for every growing business to '
                          'adopt in weeks, not years.</p>\n'
                          '<h3>Where We Work</h3>\n'
                          '<p>We have offices in Pune, Bengaluru and Gurugram, and a large remote team. '
                          'Every team follows the same core working hours of 11 AM to 4 PM IST so '
                          'collaboration is easy across locations.</p>',
               'minutes': 7},
              {'module': 'Welcome to Nexora',
               'title': 'Values That Guide Us',
               'content': '<p>Our four values shape how we hire, review performance and make decisions.</p>\n'
                          '<h3>1. Customer First</h3>\n'
                          '<p>We measure success by the outcomes our customers achieve, not by the features '
                          'we ship.</p>\n'
                          '<h3>2. Own It</h3>\n'
                          '<p>If you see a problem, you own it until it is solved or handed over '
                          'clearly.</p>\n'
                          '<h3>3. Learn Every Day</h3>\n'
                          '<p>Every employee gets 40 hours of paid learning time per year, including courses '
                          'on this platform.</p>\n'
                          '<h3>4. Respect Always</h3>\n'
                          '<p>We treat colleagues, customers and partners with dignity, whatever their role '
                          'or background.</p>',
               'minutes': 7},
              {'module': 'Policies and Benefits',
               'title': 'Working Hours, Leave and Attendance',
               'content': '<p>Full-time employees receive 24 days of paid leave per year, plus 10 company '
                          'holidays. Leave is applied through the HR portal and approved by your reporting '
                          'manager.</p>\n'
                          '<h3>Hybrid Work</h3>\n'
                          '<p>Teams agree their own office days, with a minimum of two days per week in '
                          'office for office-based roles.</p>',
               'minutes': 6},
              {'module': 'Policies and Benefits',
               'title': 'Health, Insurance and Wellness',
               'content': '<p>All employees and their dependants are covered by group medical insurance of '
                          '₹5,00,000 per year. Annual health check-ups are free at partner hospitals.</p>\n'
                          '<h3>Employee Assistance Programme</h3>\n'
                          '<p>Confidential counselling is available 24×7 for you and your family through our '
                          'EAP partner.</p>',
               'minutes': 6},
              {'module': 'Tools and First 90 Days',
               'title': 'Your Day-One Toolkit',
               'content': '<p>You will receive access to email, chat, the HR portal, the IT helpdesk and '
                          'this learning platform on your first day.</p>\n'
                          '<h3>Getting Help</h3>\n'
                          '<p>Raise IT issues through the helpdesk portal. Typical response time is 4 '
                          'working hours for standard requests.</p>',
               'minutes': 6},
              {'module': 'Tools and First 90 Days',
               'title': 'Your 30-60-90 Day Plan',
               'content': '<h3>First 30 Days</h3>\n'
                          '<p>Meet your team, complete all mandatory courses, and shadow experienced '
                          'colleagues.</p>\n'
                          '<h3>Days 31-60</h3>\n'
                          '<p>Take ownership of small deliverables and agree your first-year goals with your '
                          'manager.</p>\n'
                          '<h3>Days 61-90</h3>\n'
                          '<p>Deliver independently, complete your probation review, and give feedback on '
                          'your onboarding.</p>',
               'minutes': 6}],
  'questions': [{'question': 'How many days of paid leave do full-time employees receive per year?',
                 'options': ['24 days', '12 days', '30 days', '18 days'],
                 'answer': 0},
                {'question': "Which of these is one of Nexora's four values?",
                 'options': ['Own It', 'Move Fast and Break Things', 'Profit First', 'Work Alone'],
                 'answer': 0},
                {'question': 'Where should IT issues be raised?',
                 'options': ['IT helpdesk portal',
                             'Personal email to the CEO',
                             'Company social media',
                             'Nowhere'],
                 'answer': 0},
                {'question': "What are Nexora's core collaboration hours?",
                 'options': ['11 AM to 4 PM IST', '8 AM to 10 AM IST', '6 PM to 9 PM IST', 'There are none'],
                 'answer': 0},
                {'question': 'What is the minimum number of office days per week for office-based roles?',
                 'options': ['Two', 'Five', 'Zero', 'Four'],
                 'answer': 0}]},
 {'title': 'POSH Awareness & Workplace Conduct',
  'category': 'Compliance',
  'cover': 'course-posh.jpg',
  'instructor': 0,
  'certificate': 1,
  'mandatory': 1,
  'level': 'Beginner',
  'intro': 'Mandatory annual training on preventing sexual harassment at the workplace under the POSH Act, '
           '2013.',
  'description': '<p>This mandatory course explains the Sexual Harassment of Women at Workplace (Prevention, '
                 "Prohibition and Redressal) Act, 2013, commonly called the POSH Act, and Nexora's own "
                 'policy on workplace conduct.</p><p>You will learn what constitutes harassment, how the '
                 'Internal Committee works, and how to raise or support a complaint safely. A certificate is '
                 'issued on completion and is valid for one year.</p>',
  'lessons': [{'module': 'Understanding POSH',
               'title': 'What is the POSH Act?',
               'content': '<p>The POSH Act, 2013 requires every organisation with 10 or more employees to '
                          'prevent and redress sexual harassment at the workplace, and to set up an Internal '
                          'Committee (IC) to handle complaints.</p>\n'
                          '<h3>Why It Matters</h3>\n'
                          '<p>A safe workplace is a legal obligation and a core part of our value of Respect '
                          'Always.</p>',
               'minutes': 6},
              {'module': 'Understanding POSH',
               'title': 'What Counts as Sexual Harassment',
               'content': '<p>Sexual harassment includes unwelcome physical contact, demands or requests for '
                          'sexual favours, sexually coloured remarks, showing pornography, and any other '
                          'unwelcome physical, verbal or non-verbal conduct of a sexual nature.</p>\n'
                          '<h3>Impact, Not Intent</h3>\n'
                          '<p>What matters is how the behaviour is experienced by the recipient, not what '
                          'the person intended.</p>',
               'minutes': 6},
              {'module': 'Raising and Handling Complaints',
               'title': 'The Internal Committee',
               'content': "<p>Nexora's Internal Committee is headed by a senior woman employee and includes "
                          'an external member from an NGO or legal background.</p>\n'
                          '<h3>Confidentiality</h3>\n'
                          '<p>The identity of the complainant, respondent and witnesses is kept confidential '
                          'throughout the process.</p>',
               'minutes': 6},
              {'module': 'Raising and Handling Complaints',
               'title': 'How to File a Complaint',
               'content': '<p>A written complaint can be submitted to the IC within three months of the '
                          'incident. The IC may extend this by another three months for valid reasons.</p>\n'
                          '<h3>What Happens Next</h3>\n'
                          '<p>The IC completes its inquiry within 90 days and shares its recommendations '
                          'with the employer, who must act on them within 60 days.</p>',
               'minutes': 6},
              {'module': 'Being a Responsible Colleague',
               'title': 'Bystander Intervention',
               'content': '<p>If you witness inappropriate behaviour, you can help by interrupting the '
                          'situation, supporting the affected colleague, and encouraging them to report '
                          'it.</p>',
               'minutes': 5},
              {'module': 'Being a Responsible Colleague',
               'title': 'Retaliation is Prohibited',
               'content': '<p>Victimising anyone who raises a complaint or participates in an inquiry is '
                          'itself misconduct and will be dealt with strictly.</p>',
               'minutes': 5}],
  'questions': [{'question': 'Under the POSH Act, which organisations must constitute an Internal Committee?',
                 'options': ['Those with 10 or more employees',
                             'Only government offices',
                             'Only companies with over 1,000 employees',
                             'Only listed companies'],
                 'answer': 0},
                {'question': 'Within how long should a complaint normally be filed with the IC?',
                 'options': ['Three months of the incident', 'Seven days', 'Two years', 'There is no limit'],
                 'answer': 0},
                {'question': 'When judging harassment, what matters most?',
                 'options': ['How the behaviour is experienced by the recipient',
                             'The intent of the person',
                             'The seniority of the person',
                             'Whether it happened on a weekend'],
                 'answer': 0},
                {'question': 'Within how many days must the IC complete its inquiry?',
                 'options': ['90 days', '10 days', '365 days', '180 days'],
                 'answer': 0},
                {'question': 'Is retaliating against a complainant allowed?',
                 'options': ['No, it is misconduct',
                             'Yes, if the complaint is not proven',
                             'Only by managers',
                             'Only outside office hours'],
                 'answer': 0}]},
 {'title': 'Information Security Awareness',
  'category': 'Compliance',
  'cover': 'course-infosec.jpg',
  'instructor': 1,
  'certificate': 1,
  'mandatory': 1,
  'level': 'Beginner',
  'intro': 'Protect yourself and Nexora from phishing, weak passwords and data leaks. Required for ISO 27001 '
           'compliance.',
  'description': '<p>Most security incidents start with a human mistake. This course teaches the everyday '
                 "habits that keep our customers' data and our systems safe, and is a mandatory annual "
                 'requirement under our ISO 27001 certification.</p>',
  'lessons': [{'module': 'Threats You Will Face',
               'title': 'Recognising Phishing',
               'content': '<p>Phishing emails try to trick you into clicking a link, opening an attachment '
                          'or sharing credentials. Watch for urgency, unexpected attachments, mismatched '
                          'sender addresses and requests to bypass normal process.</p>\n'
                          "<h3>Report, Don't Delete</h3>\n"
                          "<p>Use the 'Report Phishing' button in your mail client. Reports help the "
                          'security team protect everyone.</p>',
               'minutes': 6},
              {'module': 'Threats You Will Face',
               'title': 'Social Engineering',
               'content': '<p>Attackers may phone you pretending to be IT support or a senior leader. Always '
                          'verify the request through a known channel before acting.</p>',
               'minutes': 5},
              {'module': 'Protecting Accounts and Devices',
               'title': 'Passwords and MFA',
               'content': '<p>Use a passphrase of at least 14 characters, never reuse work passwords '
                          'elsewhere, and keep multi-factor authentication (MFA) switched on for every '
                          'company account.</p>',
               'minutes': 5},
              {'module': 'Protecting Accounts and Devices',
               'title': 'Device and Clean Desk Rules',
               'content': '<p>Lock your screen whenever you step away (Windows + L or Ctrl + Cmd + Q). Never '
                          'leave laptops in vehicles, and keep printed confidential documents locked '
                          'away.</p>',
               'minutes': 5},
              {'module': 'Handling Data Safely',
               'title': 'Data Classification',
               'content': '<p>Nexora classifies data as Public, Internal, Confidential or Restricted. '
                          'Customer data is always Confidential or Restricted.</p>',
               'minutes': 5},
              {'module': 'Handling Data Safely',
               'title': 'Reporting an Incident',
               'content': '<p>If you suspect a security incident, such as a lost laptop or a clicked '
                          'phishing link, report it to the security team immediately. Speed matters more '
                          'than blame.</p>',
               'minutes': 5}],
  'questions': [{'question': 'What should you do with a suspected phishing email?',
                 'options': ['Report it using the Report Phishing button',
                             'Forward it to your whole team',
                             'Reply and ask if it is genuine',
                             'Click the link to check'],
                 'answer': 0},
                {'question': 'What is the recommended minimum length for a passphrase?',
                 'options': ['14 characters', '6 characters', '4 characters', '8 characters'],
                 'answer': 0},
                {'question': 'Customer data at Nexora is classified as:',
                 'options': ['Confidential or Restricted', 'Public', 'Internal only', 'Unclassified'],
                 'answer': 0},
                {'question': 'A caller claiming to be IT asks for your password. You should:',
                 'options': ['Refuse and verify through a known channel',
                             'Share it if they sound senior',
                             'Email it instead',
                             'Share only half'],
                 'answer': 0},
                {'question': 'You clicked a suspicious link by mistake. What next?',
                 'options': ['Report it to the security team immediately',
                             'Ignore it',
                             'Restart your laptop and forget it',
                             'Wait a week'],
                 'answer': 0}]},
 {'title': 'Data Privacy Essentials: DPDP Act 2023',
  'category': 'Compliance',
  'cover': 'course-dpdp.jpg',
  'instructor': 1,
  'certificate': 1,
  'mandatory': 1,
  'level': 'Beginner',
  'intro': "Understand India's Digital Personal Data Protection Act, 2023 and how it changes the way we "
           'handle customer and employee data.',
  'description': "<p>The Digital Personal Data Protection (DPDP) Act, 2023 is India's first comprehensive "
                 'data protection law. This course explains the key concepts, your responsibilities, and how '
                 'Nexora complies.</p>',
  'lessons': [{'module': 'Key Concepts',
               'title': 'Data Principals and Data Fiduciaries',
               'content': '<p>Under the DPDP Act, the individual whose data is processed is the <b>Data '
                          'Principal</b>. The organisation that decides why and how the data is processed is '
                          'the <b>Data Fiduciary</b>.</p>',
               'minutes': 5},
              {'module': 'Key Concepts',
               'title': 'Lawful Processing and Consent',
               'content': '<p>Personal data may be processed only for a lawful purpose, with free, specific, '
                          'informed and unambiguous consent, or for certain legitimate uses defined in the '
                          'Act.</p>',
               'minutes': 5},
              {'module': 'Rights and Obligations',
               'title': 'Rights of Data Principals',
               'content': '<p>Individuals have the right to access information about their data, to '
                          'correction and erasure, to grievance redressal, and to nominate another person to '
                          'exercise their rights.</p>',
               'minutes': 5},
              {'module': 'Rights and Obligations',
               'title': 'Penalties and the Data Protection Board',
               'content': '<p>The Data Protection Board of India can impose penalties of up to ₹250 crore '
                          'for failing to take reasonable security safeguards to prevent a personal data '
                          'breach.</p>',
               'minutes': 5}],
  'questions': [{'question': 'Under the DPDP Act, the person whose data is processed is called the:',
                 'options': ['Data Principal', 'Data Fiduciary', 'Data Processor', 'Data Owner'],
                 'answer': 0},
                {'question': 'Which body enforces the DPDP Act?',
                 'options': ['Data Protection Board of India', 'SEBI', 'RBI', 'CERT-In'],
                 'answer': 0},
                {'question': 'Maximum penalty for failing to prevent a personal data breach:',
                 'options': ['Up to ₹250 crore', 'Up to ₹1 lakh', 'Up to ₹10 crore', 'No penalty'],
                 'answer': 0},
                {'question': 'Valid consent under the Act must be:',
                 'options': ['Free, specific, informed and unambiguous',
                             'Implied by silence',
                             'Given only verbally',
                             'Optional'],
                 'answer': 0}]},
 {'title': 'Consultative Selling Fundamentals',
  'category': 'Sales',
  'cover': 'course-selling.jpg',
  'instructor': 2,
  'certificate': 0,
  'mandatory': 0,
  'level': 'Beginner',
  'intro': 'Move from pitching features to solving customer problems. Discovery, value mapping and handling '
           'objections in B2B sales.',
  'description': "<p>Customers don't buy software; they buy better outcomes. This course teaches Nexora's "
                 'consultative selling approach, from the first discovery call to a confident close.</p>',
  'lessons': [{'module': 'Discovery',
               'title': 'Asking Great Questions',
               'content': "<p>Good discovery uses open questions to understand the customer's situation, "
                          'problems, the impact of those problems, and what a solution would be worth to '
                          'them.</p>\n'
                          '<h3>Listen More Than You Talk</h3>\n'
                          '<p>Aim for the customer to speak at least 60% of the time in a discovery '
                          'call.</p>',
               'minutes': 6},
              {'module': 'Discovery',
               'title': 'Qualifying Opportunities',
               'content': '<p>Use a simple framework: Budget, Authority, Need and Timeline. An opportunity '
                          'missing two or more is unlikely to close this quarter.</p>',
               'minutes': 5},
              {'module': 'Value and Objections',
               'title': 'Building the Value Story',
               'content': '<p>Connect each capability you present to a specific pain the customer told you '
                          'about, and quantify the impact in time or money saved.</p>',
               'minutes': 5},
              {'module': 'Value and Objections',
               'title': 'Handling Objections',
               'content': '<p>Acknowledge the concern, ask a clarifying question, respond with evidence, and '
                          'confirm the objection has been resolved before moving on.</p>',
               'minutes': 5}],
  'questions': [{'question': 'In a discovery call, the customer should ideally speak for at least:',
                 'options': ['60% of the time', '10% of the time', 'None of the time', '25% of the time'],
                 'answer': 0},
                {'question': 'BANT stands for:',
                 'options': ['Budget, Authority, Need, Timeline',
                             'Buy, Ask, Negotiate, Track',
                             'Brand, Audience, Niche, Target',
                             'Benefit, Action, Next, Time'],
                 'answer': 0},
                {'question': 'The first step in handling an objection is to:',
                 'options': ['Acknowledge the concern',
                             'Offer a discount',
                             'Change the topic',
                             'Argue the point'],
                 'answer': 0}]},
 {'title': 'Leadership Essentials for New Managers',
  'category': 'Leadership',
  'cover': 'course-leadership.jpg',
  'instructor': 2,
  'certificate': 1,
  'mandatory': 0,
  'level': 'Intermediate',
  'intro': 'Make the leap from individual contributor to manager: delegation, feedback, one-on-ones and '
           'running effective teams.',
  'description': '<p>Your first management role is one of the biggest career transitions you will make. This '
                 'course gives new managers practical tools for setting goals, giving feedback, delegating '
                 "and supporting their team's growth.</p>",
  'lessons': [{'module': 'From Doer to Leader',
               'title': 'Your New Role',
               'content': "<p>As a manager, your success is measured by your team's results. The skills that "
                          'made you a great individual contributor are necessary but no longer '
                          'sufficient.</p>',
               'minutes': 5},
              {'module': 'From Doer to Leader',
               'title': 'Effective One-on-Ones',
               'content': '<p>Hold a 30-minute one-on-one with each direct report every week or fortnight. '
                          'Let them set the agenda; your job is to listen, coach and remove blockers.</p>',
               'minutes': 5},
              {'module': 'Feedback and Delegation',
               'title': 'The SBI Feedback Model',
               'content': '<p>Describe the <b>Situation</b>, the specific <b>Behaviour</b> you observed, and '
                          'its <b>Impact</b>. SBI keeps feedback factual and actionable, whether positive or '
                          'constructive.</p>',
               'minutes': 5},
              {'module': 'Feedback and Delegation',
               'title': 'Delegating Well',
               'content': '<p>Delegate the outcome, not just the task. Agree what success looks like, the '
                          'level of authority, and when you will check in.</p>',
               'minutes': 5}],
  'questions': [{'question': "In the SBI model, what does 'I' stand for?",
                 'options': ['Impact', 'Intent', 'Idea', 'Instruction'],
                 'answer': 0},
                {'question': 'Who should set the agenda of a one-on-one?',
                 'options': ['The direct report', 'HR', "The manager's manager", 'Nobody'],
                 'answer': 0},
                {'question': 'Good delegation focuses on:',
                 'options': ['The outcome and level of authority',
                             'Only the deadline',
                             'Doing it yourself',
                             'Micromanaging every step'],
                 'answer': 0},
                {'question': "A manager's success is primarily measured by:",
                 'options': ["The team's results",
                             'Personal output only',
                             'Hours worked',
                             'Number of meetings'],
                 'answer': 0}]},
 {'title': 'Python for Data Analysis',
  'category': 'Technical',
  'cover': 'course-python.jpg',
  'instructor': 3,
  'certificate': 1,
  'mandatory': 0,
  'level': 'Intermediate',
  'intro': 'Hands-on introduction to analysing business data with Python and pandas, from loading a CSV to '
           'building summary reports.',
  'description': '<p>Learn to explore, clean and summarise data with Python. Designed for analysts and '
                 "engineers who work with operational data, this course uses examples from Nexora's own "
                 'sales and support datasets.</p>',
  'lessons': [{'module': 'Getting Started',
               'title': 'Setting Up Your Environment',
               'content': '<p>Install Python 3.12 or later, then install the analysis libraries with <code '
                          'class="inline-code">pip install pandas matplotlib jupyter</code>. We recommend '
                          'working in Jupyter notebooks for this course.</p>',
               'minutes': 5},
              {'module': 'Getting Started',
               'title': 'Loading Data with pandas',
               'content': '<p>Read a CSV file into a DataFrame with <code class="inline-code">df = '
                          "pd.read_csv('sales.csv')</code>. Use <code "
                          'class="inline-code">df.head()</code>, <code class="inline-code">df.info()</code> '
                          'and <code class="inline-code">df.describe()</code> to get a first look at the '
                          'data.</p>',
               'minutes': 6},
              {'module': 'Cleaning and Analysing',
               'title': 'Cleaning Messy Data',
               'content': '<p>Handle missing values with <code class="inline-code">dropna()</code> or <code '
                          'class="inline-code">fillna()</code>, fix types with <code '
                          'class="inline-code">astype()</code>, and remove duplicates with <code '
                          'class="inline-code">drop_duplicates()</code>.</p>',
               'minutes': 6},
              {'module': 'Cleaning and Analysing',
               'title': 'Grouping and Aggregation',
               'content': '<p>Summarise data with <code '
                          'class="inline-code">df.groupby(\'region\')[\'revenue\'].sum()</code>. Combine '
                          'several aggregations at once using <code class="inline-code">agg()</code>.</p>',
               'minutes': 5},
              {'module': 'Reporting',
               'title': 'Visualising Results',
               'content': '<p>Create quick charts with <code '
                          'class="inline-code">df.plot(kind=\'bar\')</code>. Always label axes and add a '
                          'title so the chart can be understood on its own.</p>',
               'minutes': 5}],
  'questions': [{'question': 'Which function reads a CSV file into a DataFrame?',
                 'options': ['pd.read_csv()', 'pd.open()', 'pd.load_file()', 'csv.frame()'],
                 'answer': 0},
                {'question': 'Which method removes duplicate rows?',
                 'options': ['drop_duplicates()', 'remove_same()', 'unique_rows()', 'dedupe()'],
                 'answer': 0},
                {'question': "df.groupby('region')['revenue'].sum() returns:",
                 'options': ['Total revenue per region',
                             'The first row',
                             'The number of regions',
                             'An error'],
                 'answer': 0},
                {'question': 'Which method gives summary statistics of numeric columns?',
                 'options': ['describe()', 'summary()', 'stats()', 'info_all()'],
                 'answer': 0}]},
 {'title': 'Customer Service Excellence',
  'category': 'Customer Success',
  'cover': 'course-service.jpg',
  'instructor': 2,
  'certificate': 0,
  'mandatory': 0,
  'level': 'Beginner',
  'intro': 'Deliver support customers rave about: empathy, clear communication, de-escalation and meeting '
           'SLAs.',
  'description': '<p>Every interaction with a customer shapes how they feel about Nexora. This course covers '
                 'the communication habits and processes that turn support tickets into loyal customers.</p>',
  'lessons': [{'module': 'Communication',
               'title': 'Empathy in Practice',
               'content': "<p>Acknowledge the customer's frustration before jumping to solutions. A sentence "
                          "like 'I understand this has delayed your month-end close' builds trust "
                          'immediately.</p>',
               'minutes': 5},
              {'module': 'Communication',
               'title': 'Writing Clear Replies',
               'content': '<p>Lead with the answer, use short paragraphs and numbered steps, and end with a '
                          'clear next action and timeline.</p>',
               'minutes': 5},
              {'module': 'Difficult Situations',
               'title': 'De-escalation',
               'content': '<p>Stay calm, let the customer finish, summarise their issue back to them, and '
                          'commit to a specific next step. Escalate early if you cannot resolve it within '
                          'SLA.</p>',
               'minutes': 5},
              {'module': 'Difficult Situations',
               'title': 'Meeting SLAs',
               'content': "<p>Nexora's standard SLA is a first response within 4 business hours and "
                          'resolution of P1 issues within 24 hours.</p>',
               'minutes': 5}],
  'questions': [{'question': 'What should you do first with a frustrated customer?',
                 'options': ['Acknowledge their frustration',
                             "Explain it's not your fault",
                             'Transfer the call',
                             'Offer a refund immediately'],
                 'answer': 0},
                {'question': "Nexora's first-response SLA is:",
                 'options': ['4 business hours', '5 minutes', '3 days', '1 week'],
                 'answer': 0},
                {'question': 'A good written reply should:',
                 'options': ['Lead with the answer and give a clear next step',
                             'Be as long as possible',
                             'Avoid timelines',
                             'Use only technical jargon'],
                 'answer': 0}]}]
