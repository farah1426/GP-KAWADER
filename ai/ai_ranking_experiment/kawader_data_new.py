# Synthetic CV benchmark v2. Provisional evidence-based labels; human review required.
DATA = {1: {'title': 'Electrical Commissioning Lead',
     'job_description': 'Electrical Commissioning Lead\n'
                        'Required: degree in Electrical Engineering; 7+ years of relevant experience; '
                        'Electrical safety switching authorization. Demonstrated hands-on responsibility '
                        'for: commissioned 33 kV switchgear and signed energization records; performed relay '
                        'injection and protection coordination tests; led E-house FAT and SAT acceptance. '
                        'Preferred: managed multi-vendor outage planning.',
     'cvs': [{'cv_id': 1,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; General site safety '
                         'training.\n'
                         'Career history: Operations Assistant | Alder Group (fictional) | 2023–2026 (3 '
                         'years of relevant work).\n'
                         'Supported factory inspection scheduling. Prepared single-line diagrams and punch '
                         'lists for the authorised switching team. Recorded test readings while a protection '
                         'specialist approved the settings. Maintained weekly progress records.',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 2,
              'cv_text': 'Electrical Design Engineer | Linden Consulting (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         'Responsibilities: Commissioned 33 kv switchgear and signed energization records. '
                         'Used secondary injection equipment to verify relay settings and selectivity. '
                         'Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses. Managed multi-vendor outage planning.\n'
                         'Professional development: Electrical safety switching authorization\n'
                         'University qualification: Bachelor’s degree in Mechanical Engineering',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 3,
              'cv_text': 'Electrical Design Engineer\n'
                         'WORK HISTORY\n'
                         'Electrical Design Engineer | Juniper Consulting (fictional) | 2016–2026 (10 years '
                         'of relevant work)\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 4,
              'cv_text': 'Electrical Commissioning Lead\n'
                         'WORK HISTORY\n'
                         'Electrical Commissioning Lead | Juniper Group (fictional) | 2020–2026 (6 years of '
                         'relevant work)\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'Electrical safety switching authorization',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 5,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Cobalt Services (fictional) | '
                         '2012–2026 (14 years of relevant work).\n'
                         'Used secondary injection equipment to verify relay settings and selectivity. Led '
                         'e-house fat and sat acceptance. Signed off medium-voltage energisation after '
                         'completing commissioning checks on 33 kV panels. Managed multi-vendor outage '
                         'planning.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 6,
              'cv_text': 'Qualifications: Bachelor’s degree in Mechanical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Cobalt Group (fictional) | 2023–2026 '
                         '(3 years of relevant work).\n'
                         'Commissioned 33 kv switchgear and signed energization records. Booked inspection '
                         'visits and tracked vendor documentation. Recorded test readings while a protection '
                         'specialist approved the settings. Managed multi-vendor outage planning.',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 7,
              'cv_text': 'Electrical Design Engineer\n'
                         'WORK HISTORY\n'
                         'Electrical Design Engineer | Harbour Services (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         '- Reviewed switchgear drawings without energization authority.\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 8,
              'cv_text': 'Project Support Coordinator\n'
                         'WORK HISTORY\n'
                         'Project Support Coordinator | Cypress Works (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         '- Booked inspection visits and tracked vendor documentation.\n'
                         '- Recorded test readings while a protection specialist approved the settings.\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 9,
              'cv_text': 'Professional profile\n'
                         'Project Support Coordinator with 2 years of relevant experience.\n'
                         'Selected assignments at Harbour Consulting (fictional) (2024–2026):\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: General site safety training.',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 10,
              'cv_text': 'Electrical Design Engineer | Meridian Consulting (fictional) | 2019–2026 (7 years '
                         'of relevant work)\n'
                         'Responsibilities: Observed relay testing and prepared drawing revisions. '
                         'Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses. Commissioned 33 kv switchgear and signed energization records. '
                         'Managed multi-vendor outage planning.\n'
                         'Professional development: Electrical safety switching authorization\n'
                         'University qualification: Bachelor’s degree in Electrical Engineering',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 11,
              'cv_text': 'Electrical Commissioning Lead\n'
                         'WORK HISTORY\n'
                         'Electrical Commissioning Lead | Juniper Group (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'Electrical safety switching authorization',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 12,
              'cv_text': 'Career summary — Electrical Commissioning Lead\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Commissioning Lead | Cypress Group (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: General site safety training',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 13,
              'cv_text': 'Electrical Design Engineer | Cobalt Technologies (fictional) | 2017–2026 (9 years '
                         'of relevant work)\n'
                         'Responsibilities: Used secondary injection equipment to verify relay settings and '
                         'selectivity. Signed off medium-voltage energisation after completing commissioning '
                         'checks on 33 kV panels. Led e-house fat and sat acceptance. Managed multi-vendor '
                         'outage planning.\n'
                         'Professional development: Electrical safety switching authorization\n'
                         'University qualification: Bachelor’s degree in Mechanical Engineering',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 14,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; General site safety '
                         'training.\n'
                         'Career history: Electrical Design Engineer | Cobalt Group (fictional) | 2013–2026 '
                         '(13 years of relevant work).\n'
                         'Commissioned 33 kv switchgear and signed energization records. Led e-house fat and '
                         'sat acceptance. Performed relay injection and protection coordination tests. '
                         'Managed multi-vendor outage planning.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 15,
              'cv_text': 'Qualifications: Bachelor’s degree in Mechanical Engineering; General site safety '
                         'training.\n'
                         'Career history: Operations Assistant | Meridian Consulting (fictional) | 2012–2026 '
                         '(14 years of relevant work).\n'
                         'Reviewed switchgear drawings without energization authority. Booked inspection '
                         'visits and tracked vendor documentation. Recorded test readings while a protection '
                         'specialist approved the settings. Coordinated internal review meetings.',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 16,
              'cv_text': 'Professional profile\n'
                         'Electrical Design Engineer with 9 years of relevant experience.\n'
                         'Selected assignments at Linden Group (fictional) (2017–2026):\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: Electrical safety switching authorization.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 17,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; General site safety '
                         'training.\n'
                         'Career history: Electrical Commissioning Lead | Harbour Services (fictional) | '
                         '2020–2026 (6 years of relevant work).\n'
                         'Prepared single-line diagrams and punch lists for the authorised switching team. '
                         'Performed relay injection and protection coordination tests. Represented the owner '
                         'during factory and site acceptance of prefabricated electrical houses. Maintained '
                         'weekly progress records.',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 18,
              'cv_text': 'Career summary — Electrical Design Engineer\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'Electrical Design Engineer | Juniper Works (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Recorded test readings while a protection specialist approved the settings.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: General site safety training',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 19,
              'cv_text': 'Professional profile\n'
                         'Electrical Commissioning Lead with 12 years of relevant experience.\n'
                         'Selected assignments at Harbour Group (fictional) (2014–2026):\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Academic background: Bachelor’s degree in Mechanical Engineering.\n'
                         'Training: Electrical safety switching authorization.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 20,
              'cv_text': 'Electrical Design Engineer | Juniper Works (fictional) | 2024–2026 (2 years of '
                         'relevant work)\n'
                         'Responsibilities: Observed relay testing and prepared drawing revisions. Reviewed '
                         'switchgear drawings without energization authority. Supported factory inspection '
                         'scheduling. Managed multi-vendor outage planning.\n'
                         'Professional development: General site safety training\n'
                         'University qualification: Bachelor’s degree in Electrical Engineering',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 21,
              'cv_text': 'Electrical Commissioning Lead\n'
                         'WORK HISTORY\n'
                         'Electrical Commissioning Lead | Harbour Group (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'CREDENTIALS\n'
                         'Electrical safety switching authorization',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 22,
              'cv_text': 'Qualifications: Bachelor’s degree in Mechanical Engineering; General site safety '
                         'training.\n'
                         'Career history: Electrical Commissioning Lead | Elm Group (fictional) | 2012–2026 '
                         '(14 years of relevant work).\n'
                         'Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses. Signed off medium-voltage energisation after completing '
                         'commissioning checks on 33 kV panels. Observed relay testing and prepared drawing '
                         'revisions. Managed multi-vendor outage planning.',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 23,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; General site safety '
                         'training.\n'
                         'Career history: Electrical Commissioning Lead | Juniper Technologies (fictional) | '
                         '2013–2026 (13 years of relevant work).\n'
                         'Recorded test readings while a protection specialist approved the settings. '
                         'Prepared single-line diagrams and punch lists for the authorised switching team. '
                         'Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses. Managed multi-vendor outage planning.',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 24,
              'cv_text': 'Career summary — Electrical Design Engineer\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Design Engineer | Cobalt Services (fictional) | 2024–2026 (2 years of '
                         'relevant work)\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: General site safety training',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 25,
              'cv_text': 'Electrical Design Engineer | Meridian Services (fictional) | 2024–2026 (2 years of '
                         'relevant work)\n'
                         'Responsibilities: Used secondary injection equipment to verify relay settings and '
                         'selectivity. Supported factory inspection scheduling. Reviewed switchgear drawings '
                         'without energization authority. Managed multi-vendor outage planning.\n'
                         'Professional development: Electrical safety switching authorization\n'
                         'University qualification: Bachelor’s degree in Mechanical Engineering',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 26,
              'cv_text': 'Electrical Commissioning Lead\n'
                         'WORK HISTORY\n'
                         'Electrical Commissioning Lead | Linden Services (fictional) | 2015–2026 (11 years '
                         'of relevant work)\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'CREDENTIALS\n'
                         'Electrical safety switching authorization',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 27,
              'cv_text': 'Operations Assistant\n'
                         'WORK HISTORY\n'
                         'Operations Assistant | Cobalt Works (fictional) | 2024–2026 (2 years of relevant '
                         'work)\n'
                         '- Reviewed switchgear drawings without energization authority.\n'
                         '- Recorded test readings while a protection specialist approved the settings.\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 28,
              'cv_text': 'Operations Assistant\n'
                         'WORK HISTORY\n'
                         'Operations Assistant | Harbour Works (fictional) | 2025–2026 (1 years of relevant '
                         'work)\n'
                         '- Reviewed switchgear drawings without energization authority.\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Booked inspection visits and tracked vendor documentation.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 29,
              'cv_text': 'Career summary — Electrical Design Engineer\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Design Engineer | Harbour Group (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Electrical safety switching authorization',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 30,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; General site safety '
                         'training.\n'
                         'Career history: Electrical Design Engineer | Harbour Services (fictional) | '
                         '2013–2026 (13 years of relevant work).\n'
                         'Supported factory inspection scheduling. Reviewed switchgear drawings without '
                         'energization authority. Used secondary injection equipment to verify relay '
                         'settings and selectivity. Managed multi-vendor outage planning.',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 31,
              'cv_text': 'Electrical Commissioning Lead\n'
                         'WORK HISTORY\n'
                         'Electrical Commissioning Lead | Linden Group (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'Electrical safety switching authorization',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 32,
              'cv_text': 'Electrical Design Engineer | Alder Consulting (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         'Responsibilities: Represented the owner during factory and site acceptance of '
                         'prefabricated electrical houses. Recorded test readings while a protection '
                         'specialist approved the settings. Commissioned 33 kv switchgear and signed '
                         'energization records. Managed multi-vendor outage planning.\n'
                         'Professional development: General site safety training\n'
                         'University qualification: Bachelor’s degree in Electrical Engineering',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 33,
              'cv_text': 'Electrical Commissioning Lead | Elm Works (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         'Responsibilities: Commissioned 33 kv switchgear and signed energization records. '
                         'Performed relay injection and protection coordination tests. Led e-house fat and '
                         'sat acceptance. Managed multi-vendor outage planning.\n'
                         'Professional development: Electrical safety switching authorization\n'
                         'University qualification: Bachelor’s degree in Electrical Engineering',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 34,
              'cv_text': 'Career summary — Electrical Commissioning Lead\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Commissioning Lead | Linden Group (fictional) | 2012–2026 (14 years of '
                         'relevant work)\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: Electrical safety switching authorization',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 35,
              'cv_text': 'Career summary — Electrical Design Engineer\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Design Engineer | Cypress Technologies (fictional) | 2017–2026 (9 years '
                         'of relevant work)\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: General site safety training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 36,
              'cv_text': 'Professional profile\n'
                         'Electrical Commissioning Lead with 4 years of relevant experience.\n'
                         'Selected assignments at Linden Services (fictional) (2022–2026):\n'
                         '- Reviewed switchgear drawings without energization authority.\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Academic background: Bachelor’s degree in Mechanical Engineering.\n'
                         'Training: Electrical safety switching authorization.',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 37,
              'cv_text': 'Professional profile\n'
                         'Electrical Design Engineer with 9 years of relevant experience.\n'
                         'Selected assignments at Meridian Group (fictional) (2017–2026):\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Reviewed switchgear drawings without energization authority.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: General site safety training.',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 38,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Cypress Works (fictional) | 2019–2026 '
                         '(7 years of relevant work).\n'
                         'Led e-house fat and sat acceptance. Recorded test readings while a protection '
                         'specialist approved the settings. Commissioned 33 kv switchgear and signed '
                         'energization records. Managed multi-vendor outage planning.',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 39,
              'cv_text': 'Career summary — Electrical Commissioning Lead\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Commissioning Lead | Alder Services (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: General site safety training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 40,
              'cv_text': 'Professional profile\n'
                         'Electrical Design Engineer with 10 years of relevant experience.\n'
                         'Selected assignments at Elm Consulting (fictional) (2016–2026):\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Booked inspection visits and tracked vendor documentation.\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: Electrical safety switching authorization.',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 41,
              'cv_text': 'Qualifications: Bachelor’s degree in Mechanical Engineering; General site safety '
                         'training.\n'
                         'Career history: Electrical Design Engineer | Linden Works (fictional) | 2022–2026 '
                         '(4 years of relevant work).\n'
                         'Booked inspection visits and tracked vendor documentation. Reviewed switchgear '
                         'drawings without energization authority. Recorded test readings while a protection '
                         'specialist approved the settings. Managed multi-vendor outage planning.',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 42,
              'cv_text': 'Career summary — Electrical Design Engineer\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'Electrical Design Engineer | Meridian Consulting (fictional) | 2018–2026 (8 years '
                         'of relevant work)\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: Electrical safety switching authorization',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 43,
              'cv_text': 'Electrical Design Engineer\n'
                         'WORK HISTORY\n'
                         'Electrical Design Engineer | Alder Services (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'CREDENTIALS\n'
                         'Electrical safety switching authorization',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 44,
              'cv_text': 'Career summary — Electrical Commissioning Lead\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'Electrical Commissioning Lead | Harbour Technologies (fictional) | 2023–2026 (3 '
                         'years of relevant work)\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Booked inspection visits and tracked vendor documentation.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: Electrical safety switching authorization',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 45,
              'cv_text': 'Career summary — Electrical Commissioning Lead\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'Electrical Commissioning Lead | Cobalt Group (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: Electrical safety switching authorization',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 46,
              'cv_text': 'Qualifications: Bachelor’s degree in Mechanical Engineering; General site safety '
                         'training.\n'
                         'Career history: Electrical Commissioning Lead | Alder Consulting (fictional) | '
                         '2017–2026 (9 years of relevant work).\n'
                         'Performed relay injection and protection coordination tests. Prepared single-line '
                         'diagrams and punch lists for the authorised switching team. Represented the owner '
                         'during factory and site acceptance of prefabricated electrical houses. Managed '
                         'multi-vendor outage planning.',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 47,
              'cv_text': 'Operations Assistant | Cypress Works (fictional) | 2025–2026 (1 years of relevant '
                         'work)\n'
                         'Responsibilities: Recorded test readings while a protection specialist approved '
                         'the settings. Prepared single-line diagrams and punch lists for the authorised '
                         'switching team. Supported factory inspection scheduling. Prepared handover notes '
                         'for colleagues.\n'
                         'Professional development: General site safety training\n'
                         'University qualification: Bachelor’s degree in Mechanical Engineering',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 48,
              'cv_text': 'Professional profile\n'
                         'Electrical Commissioning Lead with 4 years of relevant experience.\n'
                         'Selected assignments at Linden Consulting (fictional) (2022–2026):\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: Electrical safety switching authorization.',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 49,
              'cv_text': 'Professional profile\n'
                         'Electrical Design Engineer with 1 years of relevant experience.\n'
                         'Selected assignments at Meridian Services (fictional) (2025–2026):\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Booked inspection visits and tracked vendor documentation.\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Mechanical Engineering.\n'
                         'Training: General site safety training.',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 50,
              'cv_text': 'Electrical Design Engineer\n'
                         'WORK HISTORY\n'
                         'Electrical Design Engineer | Cypress Technologies (fictional) | 2024–2026 (2 years '
                         'of relevant work)\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Recorded test readings while a protection specialist approved the settings.\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 51,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Cobalt Works (fictional) | 2022–2026 '
                         '(4 years of relevant work).\n'
                         'Reviewed switchgear drawings without energization authority. Recorded test '
                         'readings while a protection specialist approved the settings. Led e-house fat and '
                         'sat acceptance. Managed multi-vendor outage planning.',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 52,
              'cv_text': 'Professional profile\n'
                         'Electrical Commissioning Lead with 10 years of relevant experience.\n'
                         'Selected assignments at Cypress Works (fictional) (2016–2026):\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Reviewed switchgear drawings without energization authority.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: Electrical safety switching authorization.',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 53,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; General site safety '
                         'training.\n'
                         'Career history: Electrical Design Engineer | Cypress Consulting (fictional) | '
                         '2016–2026 (10 years of relevant work).\n'
                         'Observed relay testing and prepared drawing revisions. Reviewed switchgear '
                         'drawings without energization authority. Represented the owner during factory and '
                         'site acceptance of prefabricated electrical houses. Managed multi-vendor outage '
                         'planning.',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 54,
              'cv_text': 'Career summary — Electrical Commissioning Lead\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'Electrical Commissioning Lead | Cypress Consulting (fictional) | 2023–2026 (3 '
                         'years of relevant work)\n'
                         '- Booked inspection visits and tracked vendor documentation.\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: Electrical safety switching authorization',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 55,
              'cv_text': 'Electrical Design Engineer\n'
                         'WORK HISTORY\n'
                         'Electrical Design Engineer | Alder Group (fictional) | 2024–2026 (2 years of '
                         'relevant work)\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'Electrical safety switching authorization',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 56,
              'cv_text': 'Electrical Commissioning Lead\n'
                         'WORK HISTORY\n'
                         'Electrical Commissioning Lead | Linden Technologies (fictional) | 2021–2026 (5 '
                         'years of relevant work)\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'Electrical safety switching authorization',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 57,
              'cv_text': 'Operations Assistant\n'
                         'WORK HISTORY\n'
                         'Operations Assistant | Alder Services (fictional) | 2025–2026 (1 years of relevant '
                         'work)\n'
                         '- Reviewed switchgear drawings without energization authority.\n'
                         '- Booked inspection visits and tracked vendor documentation.\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 58,
              'cv_text': 'Qualifications: Bachelor’s degree in Mechanical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Harbour Services (fictional) | '
                         '2020–2026 (6 years of relevant work).\n'
                         'Observed relay testing and prepared drawing revisions. Supported factory '
                         'inspection scheduling. Signed off medium-voltage energisation after completing '
                         'commissioning checks on 33 kV panels. Managed multi-vendor outage planning.',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 59,
              'cv_text': 'Operations Assistant | Linden Services (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         'Responsibilities: Prepared single-line diagrams and punch lists for the authorised '
                         'switching team. Booked inspection visits and tracked vendor documentation. '
                         'Recorded test readings while a protection specialist approved the settings. '
                         'Managed multi-vendor outage planning.\n'
                         'Professional development: General site safety training\n'
                         'University qualification: Bachelor’s degree in Mechanical Engineering',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 60,
              'cv_text': 'Electrical Design Engineer | Cobalt Group (fictional) | 2025–2026 (1 years of '
                         'relevant work)\n'
                         'Responsibilities: Booked inspection visits and tracked vendor documentation. '
                         'Prepared single-line diagrams and punch lists for the authorised switching team. '
                         'Observed relay testing and prepared drawing revisions. Prepared handover notes for '
                         'colleagues.\n'
                         'Professional development: General site safety training\n'
                         'University qualification: Bachelor’s degree in Electrical Engineering',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 61,
              'cv_text': 'Electrical Commissioning Lead\n'
                         'WORK HISTORY\n'
                         'Electrical Commissioning Lead | Cypress Works (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Recorded test readings while a protection specialist approved the settings.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 62,
              'cv_text': 'Electrical Commissioning Lead | Juniper Group (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         'Responsibilities: Used secondary injection equipment to verify relay settings and '
                         'selectivity. Represented the owner during factory and site acceptance of '
                         'prefabricated electrical houses. Commissioned 33 kv switchgear and signed '
                         'energization records. Prepared handover notes for colleagues.\n'
                         'Professional development: Electrical safety switching authorization\n'
                         'University qualification: Bachelor’s degree in Mechanical Engineering',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 63,
              'cv_text': 'Career summary — Electrical Commissioning Lead\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Commissioning Lead | Linden Services (fictional) | 2023–2026 (3 years '
                         'of relevant work)\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: Electrical safety switching authorization',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 64,
              'cv_text': 'Electrical Commissioning Lead\n'
                         'WORK HISTORY\n'
                         'Electrical Commissioning Lead | Cypress Services (fictional) | 2018–2026 (8 years '
                         'of relevant work)\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'Electrical safety switching authorization',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 65,
              'cv_text': 'Electrical Commissioning Lead | Linden Works (fictional) | 2020–2026 (6 years of '
                         'relevant work)\n'
                         'Responsibilities: Performed relay injection and protection coordination tests. '
                         'Signed off medium-voltage energisation after completing commissioning checks on 33 '
                         'kV panels. Represented the owner during factory and site acceptance of '
                         'prefabricated electrical houses. Managed multi-vendor outage planning.\n'
                         'Professional development: Electrical safety switching authorization\n'
                         'University qualification: Bachelor’s degree in Electrical Engineering',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 66,
              'cv_text': 'Professional profile\n'
                         'Electrical Design Engineer with 12 years of relevant experience.\n'
                         'Selected assignments at Meridian Works (fictional) (2014–2026):\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: Electrical safety switching authorization.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 67,
              'cv_text': 'Professional profile\n'
                         'Electrical Design Engineer with 13 years of relevant experience.\n'
                         'Selected assignments at Linden Group (fictional) (2013–2026):\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: Electrical safety switching authorization.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 68,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; General site safety '
                         'training.\n'
                         'Career history: Electrical Design Engineer | Cobalt Group (fictional) | 2013–2026 '
                         '(13 years of relevant work).\n'
                         'Performed relay injection and protection coordination tests. Signed off '
                         'medium-voltage energisation after completing commissioning checks on 33 kV panels. '
                         'Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses. Managed multi-vendor outage planning.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 69,
              'cv_text': 'Professional profile\n'
                         'Electrical Design Engineer with 11 years of relevant experience.\n'
                         'Selected assignments at Meridian Services (fictional) (2015–2026):\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: General site safety training.',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 70,
              'cv_text': 'Professional profile\n'
                         'Electrical Design Engineer with 3 years of relevant experience.\n'
                         'Selected assignments at Meridian Services (fictional) (2023–2026):\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: Electrical safety switching authorization.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 71,
              'cv_text': 'Professional profile\n'
                         'Electrical Commissioning Lead with 12 years of relevant experience.\n'
                         'Selected assignments at Harbour Services (fictional) (2014–2026):\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: Electrical safety switching authorization.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 72,
              'cv_text': 'Project Support Coordinator\n'
                         'WORK HISTORY\n'
                         'Project Support Coordinator | Meridian Group (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 73,
              'cv_text': 'Qualifications: Bachelor’s degree in Mechanical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Alder Group (fictional) | 2012–2026 '
                         '(14 years of relevant work).\n'
                         'Led e-house fat and sat acceptance. Signed off medium-voltage energisation after '
                         'completing commissioning checks on 33 kV panels. Used secondary injection '
                         'equipment to verify relay settings and selectivity. Managed multi-vendor outage '
                         'planning.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 74,
              'cv_text': 'Career summary — Electrical Commissioning Lead\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Commissioning Lead | Linden Services (fictional) | 2019–2026 (7 years '
                         'of relevant work)\n'
                         '- Booked inspection visits and tracked vendor documentation.\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: Electrical safety switching authorization',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 75,
              'cv_text': 'Career summary — Electrical Design Engineer\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Design Engineer | Harbour Consulting (fictional) | 2017–2026 (9 years '
                         'of relevant work)\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: Electrical safety switching authorization',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 76,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Commissioning Lead | Cobalt Technologies (fictional) | '
                         '2025–2026 (1 years of relevant work).\n'
                         'Used secondary injection equipment to verify relay settings and selectivity. '
                         'Signed off medium-voltage energisation after completing commissioning checks on 33 '
                         'kV panels. Led e-house fat and sat acceptance. Coordinated internal review '
                         'meetings.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 77,
              'cv_text': 'Electrical Commissioning Lead | Cypress Technologies (fictional) | 2025–2026 (1 '
                         'years of relevant work)\n'
                         'Responsibilities: Represented the owner during factory and site acceptance of '
                         'prefabricated electrical houses. Commissioned 33 kv switchgear and signed '
                         'energization records. Used secondary injection equipment to verify relay settings '
                         'and selectivity. Managed multi-vendor outage planning.\n'
                         'Professional development: Electrical safety switching authorization\n'
                         'University qualification: Bachelor’s degree in Electrical Engineering',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 78,
              'cv_text': 'Career summary — Electrical Design Engineer\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Design Engineer | Meridian Consulting (fictional) | 2019–2026 (7 years '
                         'of relevant work)\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: General site safety training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 79,
              'cv_text': 'Career summary — Electrical Commissioning Lead\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Commissioning Lead | Cobalt Group (fictional) | 2014–2026 (12 years of '
                         'relevant work)\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Certification / training: General site safety training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 80,
              'cv_text': 'Career summary — Electrical Commissioning Lead\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Commissioning Lead | Alder Works (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: Electrical safety switching authorization',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 81,
              'cv_text': 'Professional profile\n'
                         'Electrical Design Engineer with 14 years of relevant experience.\n'
                         'Selected assignments at Harbour Works (fictional) (2012–2026):\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Reviewed switchgear drawings without energization authority.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Mechanical Engineering.\n'
                         'Training: General site safety training.',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 82,
              'cv_text': 'Electrical Design Engineer | Alder Technologies (fictional) | 2022–2026 (4 years '
                         'of relevant work)\n'
                         'Responsibilities: Prepared single-line diagrams and punch lists for the authorised '
                         'switching team. Recorded test readings while a protection specialist approved the '
                         'settings. Booked inspection visits and tracked vendor documentation. Coordinated '
                         'internal review meetings.\n'
                         'Professional development: General site safety training\n'
                         'University qualification: Bachelor’s degree in Electrical Engineering',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 83,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; General site safety '
                         'training.\n'
                         'Career history: Electrical Commissioning Lead | Meridian Technologies (fictional) '
                         '| 2024–2026 (2 years of relevant work).\n'
                         'Booked inspection visits and tracked vendor documentation. Commissioned 33 kv '
                         'switchgear and signed energization records. Performed relay injection and '
                         'protection coordination tests. Managed multi-vendor outage planning.',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 84,
              'cv_text': 'Electrical Design Engineer\n'
                         'WORK HISTORY\n'
                         'Electrical Design Engineer | Alder Services (fictional) | 2014–2026 (12 years of '
                         'relevant work)\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Reviewed switchgear drawings without energization authority.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 85,
              'cv_text': 'Electrical Commissioning Lead\n'
                         'WORK HISTORY\n'
                         'Electrical Commissioning Lead | Linden Works (fictional) | 2012–2026 (14 years of '
                         'relevant work)\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Commissioned 33 kv switchgear and signed energization records.\n'
                         '- Performed relay injection and protection coordination tests.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 86,
              'cv_text': 'Career summary — Electrical Design Engineer\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Design Engineer | Cobalt Services (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Observed relay testing and prepared drawing revisions.\n'
                         '- Booked inspection visits and tracked vendor documentation.\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: General site safety training',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 87,
              'cv_text': 'Qualifications: Bachelor’s degree in Mechanical Engineering; General site safety '
                         'training.\n'
                         'Career history: Electrical Design Engineer | Cobalt Group (fictional) | 2019–2026 '
                         '(7 years of relevant work).\n'
                         'Performed relay injection and protection coordination tests. Reviewed switchgear '
                         'drawings without energization authority. Led e-house fat and sat acceptance. '
                         'Maintained weekly progress records.',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 88,
              'cv_text': 'Electrical Commissioning Lead | Juniper Group (fictional) | 2014–2026 (12 years of '
                         'relevant work)\n'
                         'Responsibilities: Observed relay testing and prepared drawing revisions. '
                         'Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses. Commissioned 33 kv switchgear and signed energization records. '
                         'Prepared handover notes for colleagues.\n'
                         'Professional development: General site safety training\n'
                         'University qualification: Bachelor’s degree in Mechanical Engineering',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 89,
              'cv_text': 'Career summary — Electrical Commissioning Lead\n'
                         'Bachelor’s degree in Electrical Engineering\n'
                         'Electrical Commissioning Lead | Harbour Works (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         '- Led e-house fat and sat acceptance.\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: Electrical safety switching authorization',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 90,
              'cv_text': 'Electrical Commissioning Lead | Alder Group (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         'Responsibilities: Commissioned 33 kv switchgear and signed energization records. '
                         'Used secondary injection equipment to verify relay settings and selectivity. Led '
                         'e-house fat and sat acceptance. Prepared handover notes for colleagues.\n'
                         'Professional development: Electrical safety switching authorization\n'
                         'University qualification: Bachelor’s degree in Electrical Engineering',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 91,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Juniper Consulting (fictional) | '
                         '2015–2026 (11 years of relevant work).\n'
                         'Performed relay injection and protection coordination tests. Commissioned 33 kv '
                         'switchgear and signed energization records. Led e-house fat and sat acceptance. '
                         'Prepared handover notes for colleagues.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 92,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Cobalt Technologies (fictional) | '
                         '2021–2026 (5 years of relevant work).\n'
                         'Booked inspection visits and tracked vendor documentation. Performed relay '
                         'injection and protection coordination tests. Reviewed switchgear drawings without '
                         'energization authority. Maintained weekly progress records.',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 93,
              'cv_text': 'Professional profile\n'
                         'Electrical Commissioning Lead with 8 years of relevant experience.\n'
                         'Selected assignments at Harbour Group (fictional) (2018–2026):\n'
                         '- Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses.\n'
                         '- Signed off medium-voltage energisation after completing commissioning checks on '
                         '33 kV panels.\n'
                         '- Used secondary injection equipment to verify relay settings and selectivity.\n'
                         '- Managed multi-vendor outage planning.\n'
                         'Academic background: Bachelor’s degree in Electrical Engineering.\n'
                         'Training: Electrical safety switching authorization.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 94,
              'cv_text': 'Electrical Design Engineer | Harbour Technologies (fictional) | 2016–2026 (10 '
                         'years of relevant work)\n'
                         'Responsibilities: Led e-house fat and sat acceptance. Performed relay injection '
                         'and protection coordination tests. Signed off medium-voltage energisation after '
                         'completing commissioning checks on 33 kV panels. Maintained weekly progress '
                         'records.\n'
                         'Professional development: Electrical safety switching authorization\n'
                         'University qualification: Bachelor’s degree in Mechanical Engineering',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 95,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Cypress Works (fictional) | 2012–2026 '
                         '(14 years of relevant work).\n'
                         'Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses. Performed relay injection and protection coordination tests. '
                         'Commissioned 33 kv switchgear and signed energization records. Maintained weekly '
                         'progress records.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 96,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Commissioning Lead | Cobalt Services (fictional) | '
                         '2013–2026 (13 years of relevant work).\n'
                         'Led e-house fat and sat acceptance. Commissioned 33 kv switchgear and signed '
                         'energization records. Used secondary injection equipment to verify relay settings '
                         'and selectivity. Managed multi-vendor outage planning.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 97,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Meridian Works (fictional) | '
                         '2022–2026 (4 years of relevant work).\n'
                         'Used secondary injection equipment to verify relay settings and selectivity. '
                         'Commissioned 33 kv switchgear and signed energization records. Led e-house fat and '
                         'sat acceptance. Coordinated internal review meetings.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 98,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Linden Services (fictional) | '
                         '2016–2026 (10 years of relevant work).\n'
                         'Represented the owner during factory and site acceptance of prefabricated '
                         'electrical houses. Used secondary injection equipment to verify relay settings and '
                         'selectivity. Signed off medium-voltage energisation after completing commissioning '
                         'checks on 33 kV panels. Managed multi-vendor outage planning.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 99,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical Engineering; Electrical safety '
                         'switching authorization.\n'
                         'Career history: Electrical Design Engineer | Cypress Consulting (fictional) | '
                         '2020–2026 (6 years of relevant work).\n'
                         'Led e-house fat and sat acceptance. Used secondary injection equipment to verify '
                         'relay settings and selectivity. Signed off medium-voltage energisation after '
                         'completing commissioning checks on 33 kV panels. Prepared handover notes for '
                         'colleagues.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 100,
              'cv_text': 'Electrical Design Engineer\n'
                         'WORK HISTORY\n'
                         'Electrical Design Engineer | Juniper Technologies (fictional) | 2013–2026 (13 '
                         'years of relevant work)\n'
                         '- Prepared single-line diagrams and punch lists for the authorised switching '
                         'team.\n'
                         '- Recorded test readings while a protection specialist approved the settings.\n'
                         '- Supported factory inspection scheduling.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Mechanical Engineering\n'
                         'CREDENTIALS\n'
                         'General site safety training',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False}]},
 2: {'title': 'Industrial Automation Safety Engineer',
     'job_description': 'Industrial Automation Safety Engineer\n'
                        'Required: degree in Electrical or Control Engineering; 5+ years of relevant '
                        'experience; TUV Functional Safety Engineer. Demonstrated hands-on responsibility '
                        'for: validated SIL 2 safety instrumented functions; performed IEC 61511 proof '
                        'testing; implemented independent safety PLC interlocks. Preferred: led hazard and '
                        'operability reviews.',
     'cvs': [{'cv_id': 1,
              'cv_text': 'PLC Controls Engineer\n'
                         'WORK HISTORY\n'
                         'PLC Controls Engineer | Juniper Technologies (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 2,
              'cv_text': 'Qualifications: Bachelor’s degree in Control Engineering; TUV Functional Safety '
                         'Engineer.\n'
                         'Career history: PLC Controls Engineer | Juniper Services (fictional) | 2014–2026 '
                         '(12 years of relevant work).\n'
                         'Validated sil 2 safety instrumented functions. Implemented independent safety plc '
                         'interlocks. Performed iec 61511 proof testing. Maintained weekly progress records.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 3,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'Industrial Automation Safety Engineer | Alder Consulting (fictional) | 2015–2026 '
                         '(11 years of relevant work)\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 4,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Electrical\n'
                         'Industrial Automation Safety Engineer | Meridian Group (fictional) | 2020–2026 (6 '
                         'years of relevant work)\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 5,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical; TUV Functional Safety Engineer.\n'
                         'Career history: PLC Controls Engineer | Juniper Services (fictional) | 2020–2026 '
                         '(6 years of relevant work).\n'
                         'Validated sil 2 safety instrumented functions. Configured hmi alarms and process '
                         'dashboards. Performed iec 61511 proof testing. Led hazard and operability reviews.',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 6,
              'cv_text': 'Project Support Coordinator\n'
                         'WORK HISTORY\n'
                         'Project Support Coordinator | Cypress Technologies (fictional) | 2025–2026 (1 '
                         'years of relevant work)\n'
                         '- Programmed standard plc sequences outside safety systems.\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Calibrated transmitters during planned maintenance.\n'
                         '- Led hazard and operability reviews.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'PLC vendor training',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 7,
              'cv_text': 'Industrial Automation Safety Engineer | Elm Works (fictional) | 2015–2026 (11 '
                         'years of relevant work)\n'
                         'Responsibilities: Built operator alarm screens on the plant HMI. Executed periodic '
                         'proof tests under the IEC 61511 lifecycle. Developed ordinary machine sequencing '
                         'in a standard controller. Coordinated internal review meetings.\n'
                         'Professional development: PLC vendor training\n'
                         'University qualification: Bachelor’s degree in Control Engineering',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 8,
              'cv_text': 'Industrial Automation Safety Engineer | Juniper Services (fictional) | 2020–2026 '
                         '(6 years of relevant work)\n'
                         'Responsibilities: Designed independent shutdown logic on a dedicated safety '
                         'controller. Verified safety instrumented loops against SIL 2 design targets. '
                         'Executed periodic proof tests under the IEC 61511 lifecycle. Led hazard and '
                         'operability reviews.\n'
                         'Professional development: TUV Functional Safety Engineer\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 9,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Industrial Automation Safety Engineer | Alder Group (fictional) | 2014–2026 (12 '
                         'years of relevant work)\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 10,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Electrical\n'
                         'Industrial Automation Safety Engineer | Alder Group (fictional) | 2020–2026 (6 '
                         'years of relevant work)\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 11,
              'cv_text': 'Qualifications: Bachelor’s degree in Control Engineering; TUV Functional Safety '
                         'Engineer.\n'
                         'Career history: Industrial Automation Safety Engineer | Cypress Technologies '
                         '(fictional) | 2019–2026 (7 years of relevant work).\n'
                         'Verified safety instrumented loops against SIL 2 design targets. Implemented '
                         'independent safety plc interlocks. Executed periodic proof tests under the IEC '
                         '61511 lifecycle. Coordinated internal review meetings.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 12,
              'cv_text': 'Professional profile\n'
                         'PLC Controls Engineer with 1 years of relevant experience.\n'
                         'Selected assignments at Elm Technologies (fictional) (2025–2026):\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Electrical.\n'
                         'Training: TUV Functional Safety Engineer.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 13,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical; TUV Functional Safety Engineer.\n'
                         'Career history: Industrial Automation Safety Engineer | Linden Group (fictional) | '
                         '2025–2026 (1 years of relevant work).\n'
                         'Designed independent shutdown logic on a dedicated safety controller. Executed '
                         'periodic proof tests under the IEC 61511 lifecycle. Verified safety instrumented '
                         'loops against SIL 2 design targets. Prepared handover notes for colleagues.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 14,
              'cv_text': 'Industrial Automation Safety Engineer\n'
                         'WORK HISTORY\n'
                         'Industrial Automation Safety Engineer | Cypress Works (fictional) | 2015–2026 (11 '
                         'years of relevant work)\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Led hazard and operability reviews.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 15,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'Industrial Automation Safety Engineer | Elm Services (fictional) | 2023–2026 (3 '
                         'years of relevant work)\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: PLC vendor training',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 16,
              'cv_text': 'Industrial Automation Safety Engineer | Cobalt Services (fictional) | 2022–2026 (4 '
                         'years of relevant work)\n'
                         'Responsibilities: Programmed standard plc sequences outside safety systems. Built '
                         'operator alarm screens on the plant HMI. Performed iec 61511 proof testing. Led '
                         'hazard and operability reviews.\n'
                         'Professional development: TUV Functional Safety Engineer\n'
                         'University qualification: Bachelor’s degree in Electrical',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 17,
              'cv_text': 'Project Support Coordinator | Elm Group (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         'Responsibilities: Programmed standard plc sequences outside safety systems. Built '
                         'operator alarm screens on the plant HMI. Calibrated transmitters during planned '
                         'maintenance. Led hazard and operability reviews.\n'
                         'Professional development: PLC vendor training\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 18,
              'cv_text': 'Industrial Automation Safety Engineer | Meridian Services (fictional) | 2020–2026 '
                         '(6 years of relevant work)\n'
                         'Responsibilities: Performed iec 61511 proof testing. Designed independent shutdown '
                         'logic on a dedicated safety controller. Validated sil 2 safety instrumented '
                         'functions. Led hazard and operability reviews.\n'
                         'Professional development: TUV Functional Safety Engineer\n'
                         'University qualification: Bachelor’s degree in Control Engineering',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 19,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'PLC Controls Engineer | Juniper Works (fictional) | 2023–2026 (3 years of relevant '
                         'work)\n'
                         '- Configured hmi alarms and process dashboards.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: PLC vendor training',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 20,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Electrical\n'
                         'Industrial Automation Safety Engineer | Alder Services (fictional) | 2019–2026 (7 '
                         'years of relevant work)\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: PLC vendor training',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 21,
              'cv_text': 'Professional profile\n'
                         'PLC Controls Engineer with 12 years of relevant experience.\n'
                         'Selected assignments at Elm Group (fictional) (2014–2026):\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Led hazard and operability reviews.\n'
                         'Academic background: Bachelor’s degree in Control Engineering.\n'
                         'Training: PLC vendor training.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 22,
              'cv_text': 'PLC Controls Engineer\n'
                         'WORK HISTORY\n'
                         'PLC Controls Engineer | Juniper Group (fictional) | 2018–2026 (8 years of relevant '
                         'work)\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 23,
              'cv_text': 'PLC Controls Engineer | Juniper Group (fictional) | 2019–2026 (7 years of relevant '
                         'work)\n'
                         'Responsibilities: Verified safety instrumented loops against SIL 2 design targets. '
                         'Performed iec 61511 proof testing. Implemented independent safety plc interlocks. '
                         'Prepared handover notes for colleagues.\n'
                         'Professional development: TUV Functional Safety Engineer\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 24,
              'cv_text': 'Professional profile\n'
                         'PLC Controls Engineer with 10 years of relevant experience.\n'
                         'Selected assignments at Juniper Group (fictional) (2016–2026):\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Control Engineering.\n'
                         'Training: PLC vendor training.',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 25,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'PLC Controls Engineer | Harbour Group (fictional) | 2022–2026 (4 years of relevant '
                         'work)\n'
                         '- Configured hmi alarms and process dashboards.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Developed ordinary machine sequencing in a standard controller.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 26,
              'cv_text': 'Project Support Coordinator | Cobalt Works (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         'Responsibilities: Programmed standard plc sequences outside safety systems. '
                         'Configured hmi alarms and process dashboards. Calibrated transmitters during '
                         'planned maintenance. Led hazard and operability reviews.\n'
                         'Professional development: PLC vendor training\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 27,
              'cv_text': 'Industrial Automation Safety Engineer | Meridian Services (fictional) | 2021–2026 '
                         '(5 years of relevant work)\n'
                         'Responsibilities: Developed ordinary machine sequencing in a standard controller. '
                         'Implemented independent safety plc interlocks. Executed periodic proof tests under '
                         'the IEC 61511 lifecycle. Prepared handover notes for colleagues.\n'
                         'Professional development: TUV Functional Safety Engineer\n'
                         'University qualification: Bachelor’s degree in Control Engineering',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 28,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical; TUV Functional Safety Engineer.\n'
                         'Career history: PLC Controls Engineer | Juniper Works (fictional) | 2017–2026 (9 '
                         'years of relevant work).\n'
                         'Implemented independent safety plc interlocks. Executed periodic proof tests under '
                         'the IEC 61511 lifecycle. Verified safety instrumented loops against SIL 2 design '
                         'targets. Led hazard and operability reviews.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 29,
              'cv_text': 'Industrial Automation Safety Engineer\n'
                         'WORK HISTORY\n'
                         'Industrial Automation Safety Engineer | Juniper Works (fictional) | 2017–2026 (9 '
                         'years of relevant work)\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 30,
              'cv_text': 'PLC Controls Engineer | Harbour Works (fictional) | 2025–2026 (1 years of relevant '
                         'work)\n'
                         'Responsibilities: Performed iec 61511 proof testing. Implemented independent '
                         'safety plc interlocks. Developed ordinary machine sequencing in a standard '
                         'controller. Coordinated internal review meetings.\n'
                         'Professional development: PLC vendor training\n'
                         'University qualification: Bachelor’s degree in Control Engineering',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 31,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'Industrial Automation Safety Engineer | Cypress Group (fictional) | 2025–2026 (1 '
                         'years of relevant work)\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Developed ordinary machine sequencing in a standard controller.\n'
                         '- Calibrated transmitters during planned maintenance.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 32,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; TUV Functional Safety '
                         'Engineer.\n'
                         'Career history: Industrial Automation Safety Engineer | Alder Consulting '
                         '(fictional) | 2024–2026 (2 years of relevant work).\n'
                         'Built operator alarm screens on the plant HMI. Assisted routine instrument '
                         'calibration. Verified safety instrumented loops against SIL 2 design targets. Led '
                         'hazard and operability reviews.',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 33,
              'cv_text': 'PLC Controls Engineer\n'
                         'WORK HISTORY\n'
                         'PLC Controls Engineer | Juniper Works (fictional) | 2025–2026 (1 years of relevant '
                         'work)\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Calibrated transmitters during planned maintenance.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical\n'
                         'CREDENTIALS\n'
                         'PLC vendor training',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 34,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Electrical\n'
                         'PLC Controls Engineer | Juniper Consulting (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 35,
              'cv_text': 'Professional profile\n'
                         'PLC Controls Engineer with 11 years of relevant experience.\n'
                         'Selected assignments at Alder Works (fictional) (2015–2026):\n'
                         '- Configured hmi alarms and process dashboards.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Led hazard and operability reviews.\n'
                         'Academic background: Bachelor’s degree in Control Engineering.\n'
                         'Training: TUV Functional Safety Engineer.',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 36,
              'cv_text': 'Industrial Automation Safety Engineer | Juniper Technologies (fictional) | '
                         '2014–2026 (12 years of relevant work)\n'
                         'Responsibilities: Validated sil 2 safety instrumented functions. Configured hmi '
                         'alarms and process dashboards. Executed periodic proof tests under the IEC 61511 '
                         'lifecycle. Led hazard and operability reviews.\n'
                         'Professional development: PLC vendor training\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 37,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical; PLC vendor training.\n'
                         'Career history: PLC Controls Engineer | Harbour Technologies (fictional) | '
                         '2014–2026 (12 years of relevant work).\n'
                         'Programmed standard plc sequences outside safety systems. Built operator alarm '
                         'screens on the plant HMI. Performed iec 61511 proof testing. Coordinated internal '
                         'review meetings.',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 38,
              'cv_text': 'PLC Controls Engineer\n'
                         'WORK HISTORY\n'
                         'PLC Controls Engineer | Alder Consulting (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Configured hmi alarms and process dashboards.\n'
                         '- Calibrated transmitters during planned maintenance.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 39,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Electrical\n'
                         'Industrial Automation Safety Engineer | Meridian Services (fictional) | 2025–2026 '
                         '(1 years of relevant work)\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Programmed standard plc sequences outside safety systems.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 40,
              'cv_text': 'Qualifications: Bachelor’s degree in Control Engineering; PLC vendor training.\n'
                         'Career history: PLC Controls Engineer | Linden Services (fictional) | 2022–2026 (4 '
                         'years of relevant work).\n'
                         'Designed independent shutdown logic on a dedicated safety controller. Executed '
                         'periodic proof tests under the IEC 61511 lifecycle. Developed ordinary machine '
                         'sequencing in a standard controller. Led hazard and operability reviews.',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 41,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical; TUV Functional Safety Engineer.\n'
                         'Career history: PLC Controls Engineer | Meridian Technologies (fictional) | '
                         '2019–2026 (7 years of relevant work).\n'
                         'Validated sil 2 safety instrumented functions. Executed periodic proof tests under '
                         'the IEC 61511 lifecycle. Implemented independent safety plc interlocks. Led hazard '
                         'and operability reviews.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 42,
              'cv_text': 'Industrial Automation Safety Engineer | Harbour Works (fictional) | 2025–2026 (1 '
                         'years of relevant work)\n'
                         'Responsibilities: Assisted routine instrument calibration. Developed ordinary '
                         'machine sequencing in a standard controller. Designed independent shutdown logic '
                         'on a dedicated safety controller. Maintained weekly progress records.\n'
                         'Professional development: TUV Functional Safety Engineer\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 43,
              'cv_text': 'Professional profile\n'
                         'PLC Controls Engineer with 10 years of relevant experience.\n'
                         'Selected assignments at Juniper Consulting (fictional) (2016–2026):\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Led hazard and operability reviews.\n'
                         'Academic background: Bachelor’s degree in Electrical.\n'
                         'Training: PLC vendor training.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 44,
              'cv_text': 'PLC Controls Engineer\n'
                         'WORK HISTORY\n'
                         'PLC Controls Engineer | Harbour Technologies (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 45,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'Industrial Automation Safety Engineer | Cobalt Works (fictional) | 2025–2026 (1 '
                         'years of relevant work)\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 46,
              'cv_text': 'Industrial Automation Safety Engineer\n'
                         'WORK HISTORY\n'
                         'Industrial Automation Safety Engineer | Cypress Technologies (fictional) | '
                         '2017–2026 (9 years of relevant work)\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 47,
              'cv_text': 'Industrial Automation Safety Engineer\n'
                         'WORK HISTORY\n'
                         'Industrial Automation Safety Engineer | Juniper Consulting (fictional) | 2020–2026 '
                         '(6 years of relevant work)\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Led hazard and operability reviews.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 48,
              'cv_text': 'Industrial Automation Safety Engineer | Alder Group (fictional) | 2021–2026 (5 '
                         'years of relevant work)\n'
                         'Responsibilities: Implemented independent safety plc interlocks. Validated sil 2 '
                         'safety instrumented functions. Performed iec 61511 proof testing. Maintained '
                         'weekly progress records.\n'
                         'Professional development: PLC vendor training\n'
                         'University qualification: Bachelor’s degree in Control Engineering',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 49,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'PLC Controls Engineer | Alder Services (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         '- Programmed standard plc sequences outside safety systems.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Configured hmi alarms and process dashboards.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 50,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Electrical\n'
                         'Industrial Automation Safety Engineer | Alder Group (fictional) | 2015–2026 (11 '
                         'years of relevant work)\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 51,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'PLC Controls Engineer | Cobalt Technologies (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: PLC vendor training',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 52,
              'cv_text': 'PLC Controls Engineer\n'
                         'WORK HISTORY\n'
                         'PLC Controls Engineer | Cobalt Services (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Developed ordinary machine sequencing in a standard controller.\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 53,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'PLC Controls Engineer | Cypress Services (fictional) | 2025–2026 (1 years of '
                         'relevant work)\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Developed ordinary machine sequencing in a standard controller.\n'
                         '- Configured hmi alarms and process dashboards.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 54,
              'cv_text': 'Professional profile\n'
                         'PLC Controls Engineer with 8 years of relevant experience.\n'
                         'Selected assignments at Linden Consulting (fictional) (2018–2026):\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Electrical.\n'
                         'Training: TUV Functional Safety Engineer.',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 55,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'PLC Controls Engineer | Linden Group (fictional) | 2024–2026 (2 years of relevant '
                         'work)\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 56,
              'cv_text': 'Industrial Automation Safety Engineer\n'
                         'WORK HISTORY\n'
                         'Industrial Automation Safety Engineer | Linden Works (fictional) | 2021–2026 (5 '
                         'years of relevant work)\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 57,
              'cv_text': 'Professional profile\n'
                         'PLC Controls Engineer with 5 years of relevant experience.\n'
                         'Selected assignments at Harbour Works (fictional) (2021–2026):\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Led hazard and operability reviews.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: PLC vendor training.',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 58,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'PLC Controls Engineer | Cobalt Works (fictional) | 2020–2026 (6 years of relevant '
                         'work)\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: PLC vendor training',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 59,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Electrical\n'
                         'PLC Controls Engineer | Harbour Group (fictional) | 2025–2026 (1 years of relevant '
                         'work)\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 60,
              'cv_text': 'Project Support Coordinator\n'
                         'WORK HISTORY\n'
                         'Project Support Coordinator | Cobalt Technologies (fictional) | 2024–2026 (2 years '
                         'of relevant work)\n'
                         '- Calibrated transmitters during planned maintenance.\n'
                         '- Configured hmi alarms and process dashboards.\n'
                         '- Programmed standard plc sequences outside safety systems.\n'
                         '- Led hazard and operability reviews.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'CREDENTIALS\n'
                         'PLC vendor training',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 61,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical; PLC vendor training.\n'
                         'Career history: PLC Controls Engineer | Alder Consulting (fictional) | 2025–2026 '
                         '(1 years of relevant work).\n'
                         'Performed iec 61511 proof testing. Built operator alarm screens on the plant HMI. '
                         'Validated sil 2 safety instrumented functions. Led hazard and operability reviews.',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 62,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Electrical\n'
                         'Industrial Automation Safety Engineer | Alder Works (fictional) | 2022–2026 (4 '
                         'years of relevant work)\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 63,
              'cv_text': 'Professional profile\n'
                         'Industrial Automation Safety Engineer with 5 years of relevant experience.\n'
                         'Selected assignments at Juniper Technologies (fictional) (2021–2026):\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Led hazard and operability reviews.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: TUV Functional Safety Engineer.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 64,
              'cv_text': 'Professional profile\n'
                         'Industrial Automation Safety Engineer with 12 years of relevant experience.\n'
                         'Selected assignments at Cobalt Group (fictional) (2014–2026):\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Calibrated transmitters during planned maintenance.\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Electrical.\n'
                         'Training: PLC vendor training.',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 65,
              'cv_text': 'Career summary — Operations Assistant\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Operations Assistant | Harbour Consulting (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Programmed standard plc sequences outside safety systems.\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Configured hmi alarms and process dashboards.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: PLC vendor training',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 66,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Electrical\n'
                         'PLC Controls Engineer | Elm Technologies (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: PLC vendor training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 67,
              'cv_text': 'Qualifications: Bachelor’s degree in Control Engineering; TUV Functional Safety '
                         'Engineer.\n'
                         'Career history: PLC Controls Engineer | Juniper Technologies (fictional) | '
                         '2015–2026 (11 years of relevant work).\n'
                         'Implemented independent safety plc interlocks. Developed ordinary machine '
                         'sequencing in a standard controller. Performed iec 61511 proof testing. '
                         'Coordinated internal review meetings.',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 68,
              'cv_text': 'Career summary — Industrial Automation Safety Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Industrial Automation Safety Engineer | Elm Group (fictional) | 2020–2026 (6 years '
                         'of relevant work)\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 69,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'PLC Controls Engineer | Harbour Technologies (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 70,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Electrical\n'
                         'PLC Controls Engineer | Harbour Consulting (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: PLC vendor training',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 71,
              'cv_text': 'Industrial Automation Safety Engineer\n'
                         'WORK HISTORY\n'
                         'Industrial Automation Safety Engineer | Linden Group (fictional) | 2014–2026 (12 '
                         'years of relevant work)\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Led hazard and operability reviews.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 72,
              'cv_text': 'Project Support Coordinator\n'
                         'WORK HISTORY\n'
                         'Project Support Coordinator | Linden Consulting (fictional) | 2024–2026 (2 years '
                         'of relevant work)\n'
                         '- Developed ordinary machine sequencing in a standard controller.\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Calibrated transmitters during planned maintenance.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical\n'
                         'CREDENTIALS\n'
                         'PLC vendor training',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 73,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical; TUV Functional Safety Engineer.\n'
                         'Career history: Industrial Automation Safety Engineer | Cobalt Works (fictional) | '
                         '2023–2026 (3 years of relevant work).\n'
                         'Verified safety instrumented loops against SIL 2 design targets. Assisted routine '
                         'instrument calibration. Built operator alarm screens on the plant HMI. Led hazard '
                         'and operability reviews.',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 74,
              'cv_text': 'Professional profile\n'
                         'Industrial Automation Safety Engineer with 6 years of relevant experience.\n'
                         'Selected assignments at Elm Works (fictional) (2020–2026):\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Led hazard and operability reviews.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: TUV Functional Safety Engineer.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 75,
              'cv_text': 'PLC Controls Engineer\n'
                         'WORK HISTORY\n'
                         'PLC Controls Engineer | Elm Group (fictional) | 2020–2026 (6 years of relevant '
                         'work)\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Led hazard and operability reviews.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 76,
              'cv_text': 'PLC Controls Engineer | Linden Services (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         'Responsibilities: Verified safety instrumented loops against SIL 2 design targets. '
                         'Designed independent shutdown logic on a dedicated safety controller. Assisted '
                         'routine instrument calibration. Led hazard and operability reviews.\n'
                         'Professional development: PLC vendor training\n'
                         'University qualification: Bachelor’s degree in Control Engineering',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 77,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'PLC Controls Engineer | Alder Works (fictional) | 2024–2026 (2 years of relevant '
                         'work)\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Programmed standard plc sequences outside safety systems.\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 78,
              'cv_text': 'Industrial Automation Safety Engineer\n'
                         'WORK HISTORY\n'
                         'Industrial Automation Safety Engineer | Elm Technologies (fictional) | 2024–2026 '
                         '(2 years of relevant work)\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Calibrated transmitters during planned maintenance.\n'
                         '- Led hazard and operability reviews.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical\n'
                         'CREDENTIALS\n'
                         'PLC vendor training',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 79,
              'cv_text': 'PLC Controls Engineer\n'
                         'WORK HISTORY\n'
                         'PLC Controls Engineer | Juniper Technologies (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         '- Developed ordinary machine sequencing in a standard controller.\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'PLC vendor training',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 80,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical; TUV Functional Safety Engineer.\n'
                         'Career history: PLC Controls Engineer | Alder Services (fictional) | 2021–2026 (5 '
                         'years of relevant work).\n'
                         'Programmed standard plc sequences outside safety systems. Performed iec 61511 '
                         'proof testing. Designed independent shutdown logic on a dedicated safety '
                         'controller. Maintained weekly progress records.',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 81,
              'cv_text': 'Professional profile\n'
                         'PLC Controls Engineer with 9 years of relevant experience.\n'
                         'Selected assignments at Elm Technologies (fictional) (2017–2026):\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Led hazard and operability reviews.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: TUV Functional Safety Engineer.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 82,
              'cv_text': 'Industrial Automation Safety Engineer | Linden Group (fictional) | 2018–2026 (8 '
                         'years of relevant work)\n'
                         'Responsibilities: Verified safety instrumented loops against SIL 2 design targets. '
                         'Performed iec 61511 proof testing. Implemented independent safety plc interlocks. '
                         'Led hazard and operability reviews.\n'
                         'Professional development: TUV Functional Safety Engineer\n'
                         'University qualification: Bachelor’s degree in Electrical',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 83,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'PLC Controls Engineer | Elm Consulting (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Configured hmi alarms and process dashboards.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: PLC vendor training',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 84,
              'cv_text': 'Operations Assistant | Cobalt Services (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         'Responsibilities: Programmed standard plc sequences outside safety systems. '
                         'Calibrated transmitters during planned maintenance. Configured hmi alarms and '
                         'process dashboards. Led hazard and operability reviews.\n'
                         'Professional development: PLC vendor training\n'
                         'University qualification: Bachelor’s degree in Control Engineering',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 85,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical; TUV Functional Safety Engineer.\n'
                         'Career history: PLC Controls Engineer | Cypress Consulting (fictional) | 2020–2026 '
                         '(6 years of relevant work).\n'
                         'Designed independent shutdown logic on a dedicated safety controller. Validated '
                         'sil 2 safety instrumented functions. Performed iec 61511 proof testing. Led hazard '
                         'and operability reviews.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 86,
              'cv_text': 'Qualifications: Bachelor’s degree in Electrical; TUV Functional Safety Engineer.\n'
                         'Career history: PLC Controls Engineer | Harbour Consulting (fictional) | 2025–2026 '
                         '(1 years of relevant work).\n'
                         'Designed independent shutdown logic on a dedicated safety controller. Calibrated '
                         'transmitters during planned maintenance. Developed ordinary machine sequencing in '
                         'a standard controller. Prepared handover notes for colleagues.',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 87,
              'cv_text': 'Operations Assistant\n'
                         'WORK HISTORY\n'
                         'Operations Assistant | Alder Consulting (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Calibrated transmitters during planned maintenance.\n'
                         '- Developed ordinary machine sequencing in a standard controller.\n'
                         '- Led hazard and operability reviews.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'PLC vendor training',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 88,
              'cv_text': 'PLC Controls Engineer\n'
                         'WORK HISTORY\n'
                         'PLC Controls Engineer | Juniper Consulting (fictional) | 2014–2026 (12 years of '
                         'relevant work)\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Programmed standard plc sequences outside safety systems.\n'
                         '- Led hazard and operability reviews.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'PLC vendor training',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 89,
              'cv_text': 'Career summary — Project Support Coordinator\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Project Support Coordinator | Linden Consulting (fictional) | 2019–2026 (7 years '
                         'of relevant work)\n'
                         '- Calibrated transmitters during planned maintenance.\n'
                         '- Developed ordinary machine sequencing in a standard controller.\n'
                         '- Configured hmi alarms and process dashboards.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: PLC vendor training',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 90,
              'cv_text': 'Professional profile\n'
                         'Industrial Automation Safety Engineer with 7 years of relevant experience.\n'
                         'Selected assignments at Linden Group (fictional) (2019–2026):\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Led hazard and operability reviews.\n'
                         'Academic background: Bachelor’s degree in Electrical.\n'
                         'Training: TUV Functional Safety Engineer.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 91,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; TUV Functional Safety '
                         'Engineer.\n'
                         'Career history: PLC Controls Engineer | Alder Technologies (fictional) | 2016–2026 '
                         '(10 years of relevant work).\n'
                         'Implemented independent safety plc interlocks. Performed iec 61511 proof testing. '
                         'Verified safety instrumented loops against SIL 2 design targets. Prepared handover '
                         'notes for colleagues.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 92,
              'cv_text': 'Industrial Automation Safety Engineer | Alder Technologies (fictional) | 2014–2026 '
                         '(12 years of relevant work)\n'
                         'Responsibilities: Executed periodic proof tests under the IEC 61511 lifecycle. '
                         'Designed independent shutdown logic on a dedicated safety controller. Validated '
                         'sil 2 safety instrumented functions. Maintained weekly progress records.\n'
                         'Professional development: TUV Functional Safety Engineer\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 93,
              'cv_text': 'Industrial Automation Safety Engineer\n'
                         'WORK HISTORY\n'
                         'Industrial Automation Safety Engineer | Harbour Group (fictional) | 2017–2026 (9 '
                         'years of relevant work)\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Developed ordinary machine sequencing in a standard controller.\n'
                         '- Performed iec 61511 proof testing.\n'
                         '- Led hazard and operability reviews.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'CREDENTIALS\n'
                         'PLC vendor training',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 94,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; PLC vendor training.\n'
                         'Career history: Industrial Automation Safety Engineer | Cypress Works (fictional) '
                         '| 2014–2026 (12 years of relevant work).\n'
                         'Calibrated transmitters during planned maintenance. Validated sil 2 safety '
                         'instrumented functions. Implemented independent safety plc interlocks. Maintained '
                         'weekly progress records.',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 95,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Control Engineering\n'
                         'PLC Controls Engineer | Harbour Consulting (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Verified safety instrumented loops against SIL 2 design targets.\n'
                         '- Led hazard and operability reviews.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 96,
              'cv_text': 'Industrial Automation Safety Engineer\n'
                         'WORK HISTORY\n'
                         'Industrial Automation Safety Engineer | Cobalt Works (fictional) | 2015–2026 (11 '
                         'years of relevant work)\n'
                         '- Validated sil 2 safety instrumented functions.\n'
                         '- Designed independent shutdown logic on a dedicated safety controller.\n'
                         '- Executed periodic proof tests under the IEC 61511 lifecycle.\n'
                         '- Led hazard and operability reviews.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Electrical\n'
                         'CREDENTIALS\n'
                         'TUV Functional Safety Engineer',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 97,
              'cv_text': 'Career summary — PLC Controls Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'PLC Controls Engineer | Harbour Works (fictional) | 2025–2026 (1 years of relevant '
                         'work)\n'
                         '- Calibrated transmitters during planned maintenance.\n'
                         '- Programmed standard plc sequences outside safety systems.\n'
                         '- Implemented independent safety plc interlocks.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: TUV Functional Safety Engineer',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 98,
              'cv_text': 'Qualifications: Bachelor’s degree in Control Engineering; TUV Functional Safety '
                         'Engineer.\n'
                         'Career history: Industrial Automation Safety Engineer | Harbour Technologies '
                         '(fictional) | 2014–2026 (12 years of relevant work).\n'
                         'Designed independent shutdown logic on a dedicated safety controller. Performed '
                         'iec 61511 proof testing. Validated sil 2 safety instrumented functions. Maintained '
                         'weekly progress records.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 99,
              'cv_text': 'PLC Controls Engineer | Elm Consulting (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         'Responsibilities: Designed independent shutdown logic on a dedicated safety '
                         'controller. Verified safety instrumented loops against SIL 2 design targets. '
                         'Executed periodic proof tests under the IEC 61511 lifecycle. Coordinated internal '
                         'review meetings.\n'
                         'Professional development: TUV Functional Safety Engineer\n'
                         'University qualification: Bachelor’s degree in Electrical',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 100,
              'cv_text': 'Career summary — Project Support Coordinator\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Project Support Coordinator | Cypress Works (fictional) | 2024–2026 (2 years of '
                         'relevant work)\n'
                         '- Assisted routine instrument calibration.\n'
                         '- Built operator alarm screens on the plant HMI.\n'
                         '- Programmed standard plc sequences outside safety systems.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: PLC vendor training',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False}]},
 3: {'title': 'International Medical Device Business Development Manager',
     'job_description': 'International Medical Device Business Development Manager\n'
                        'Required: degree in Business or Biomedical Engineering; 6+ years of relevant '
                        'experience; Medical device regulatory compliance training. Demonstrated hands-on '
                        'responsibility for: negotiated distributor contracts in multiple countries; managed '
                        'market entry under EU MDR requirements; owned cross-border tender and channel due '
                        'diligence. Preferred: managed multilingual distributor teams.',
     'cvs': [{'cv_id': 1,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 8 years of relevant experience.\n'
                         'Selected assignments at Linden Services (fictional) (2018–2026):\n'
                         '- Owned cross-border tender and channel due diligence.\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Marketing.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 2,
              'cv_text': 'Career summary — Domestic Medical Device Sales Manager\n'
                         'Bachelor’s degree in Marketing\n'
                         'Domestic Medical Device Sales Manager | Cobalt Technologies (fictional) | '
                         '2025–2026 (1 years of relevant work)\n'
                         '- Negotiated domestic hospital supply contracts.\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Prepared regional revenue forecasts for existing product lines.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: General sales training',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 3,
              'cv_text': 'Career summary — Domestic Medical Device Sales Manager\n'
                         'Bachelor’s degree in Marketing\n'
                         'Domestic Medical Device Sales Manager | Cypress Technologies (fictional) | '
                         '2015–2026 (11 years of relevant work)\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: General sales training',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 4,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 11 years of relevant experience.\n'
                         'Selected assignments at Cypress Group (fictional) (2015–2026):\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Biomedical Engineering.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 5,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 3 years of relevant experience.\n'
                         'Selected assignments at Meridian Group (fictional) (2023–2026):\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Biomedical Engineering.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 6,
              'cv_text': 'Qualifications: Bachelor’s degree in Marketing; General sales training.\n'
                         'Career history: Domestic Medical Device Sales Manager | Cypress Group (fictional) '
                         '| 2015–2026 (11 years of relevant work).\n'
                         'Supported international trade exhibitions without contract ownership. Managed '
                         'market entry under eu mdr requirements. Closed distribution agreements with '
                         'overseas medical equipment partners. Prepared handover notes for colleagues.',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 7,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 3 years of relevant experience.\n'
                         'Selected assignments at Juniper Consulting (fictional) (2023–2026):\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Owned cross-border tender and channel due diligence.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Business.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 8,
              'cv_text': 'International Medical Device Business Development Manager | Elm Technologies '
                         '(fictional) | 2018–2026 (8 years of relevant work)\n'
                         'Responsibilities: Closed distribution agreements with overseas medical equipment '
                         'partners. Directed European market launch planning against MDR obligations. '
                         'Supported international trade exhibitions without contract ownership. Managed '
                         'multilingual distributor teams.\n'
                         'Professional development: Medical device regulatory compliance training\n'
                         'University qualification: Bachelor’s degree in Business',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 9,
              'cv_text': 'Qualifications: Bachelor’s degree in Biomedical Engineering; General sales '
                         'training.\n'
                         'Career history: International Medical Device Business Development Manager | '
                         'Harbour Consulting (fictional) | 2019–2026 (7 years of relevant work).\n'
                         'Staffed overseas exhibitions and passed leads to the commercial director. Directed '
                         'European market launch planning against MDR obligations. Renewed supply agreements '
                         'with hospitals in the domestic market. Managed multilingual distributor teams.',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 10,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 13 years of relevant experience.\n'
                         'Selected assignments at Juniper Technologies (fictional) (2013–2026):\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Academic background: Bachelor’s degree in Marketing.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 11,
              'cv_text': 'Project Support Coordinator | Harbour Technologies (fictional) | 2025–2026 (1 '
                         'years of relevant work)\n'
                         'Responsibilities: Prepared regional revenue forecasts for existing product lines. '
                         'Renewed supply agreements with hospitals in the domestic market. Supported '
                         'international trade exhibitions without contract ownership. Managed multilingual '
                         'distributor teams.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Marketing',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 12,
              'cv_text': 'Qualifications: Bachelor’s degree in Business; Medical device regulatory '
                         'compliance training.\n'
                         'Career history: Domestic Medical Device Sales Manager | Juniper Services '
                         '(fictional) | 2013–2026 (13 years of relevant work).\n'
                         'Owned cross-border tender and channel due diligence. Closed distribution '
                         'agreements with overseas medical equipment partners. Directed European market '
                         'launch planning against MDR obligations. Managed multilingual distributor teams.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 13,
              'cv_text': 'Qualifications: Bachelor’s degree in Business; General sales training.\n'
                         'Career history: International Medical Device Business Development Manager | Cobalt '
                         'Works (fictional) | 2018–2026 (8 years of relevant work).\n'
                         'Led international bid submissions and assessed prospective channel partners. '
                         'Directed European market launch planning against MDR obligations. Closed '
                         'distribution agreements with overseas medical equipment partners. Managed '
                         'multilingual distributor teams.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 14,
              'cv_text': 'Professional profile\n'
                         'Project Support Coordinator with 1 years of relevant experience.\n'
                         'Selected assignments at Cypress Services (fictional) (2025–2026):\n'
                         '- Renewed supply agreements with hospitals in the domestic market.\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Prepared local sales forecasts for regulated products.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Marketing.\n'
                         'Training: General sales training.',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 15,
              'cv_text': 'Career summary — Domestic Medical Device Sales Manager\n'
                         'Bachelor’s degree in Business\n'
                         'Domestic Medical Device Sales Manager | Linden Works (fictional) | 2017–2026 (9 '
                         'years of relevant work)\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 16,
              'cv_text': 'International Medical Device Business Development Manager\n'
                         'WORK HISTORY\n'
                         'International Medical Device Business Development Manager | Juniper Consulting '
                         '(fictional) | 2017–2026 (9 years of relevant work)\n'
                         '- Owned cross-border tender and channel due diligence.\n'
                         '- Prepared regional revenue forecasts for existing product lines.\n'
                         '- Negotiated domestic hospital supply contracts.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Biomedical Engineering\n'
                         'CREDENTIALS\n'
                         'General sales training',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 17,
              'cv_text': 'Project Support Coordinator | Cobalt Services (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         'Responsibilities: Supported international trade exhibitions without contract '
                         'ownership. Negotiated domestic hospital supply contracts. Prepared local sales '
                         'forecasts for regulated products. Prepared handover notes for colleagues.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Marketing',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 18,
              'cv_text': 'International Medical Device Business Development Manager\n'
                         'WORK HISTORY\n'
                         'International Medical Device Business Development Manager | Alder Works '
                         '(fictional) | 2025–2026 (1 years of relevant work)\n'
                         '- Prepared local sales forecasts for regulated products.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business\n'
                         'CREDENTIALS\n'
                         'General sales training',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 19,
              'cv_text': 'Career summary — Domestic Medical Device Sales Manager\n'
                         'Bachelor’s degree in Marketing\n'
                         'Domestic Medical Device Sales Manager | Cobalt Services (fictional) | 2018–2026 (8 '
                         'years of relevant work)\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 20,
              'cv_text': 'International Medical Device Business Development Manager\n'
                         'WORK HISTORY\n'
                         'International Medical Device Business Development Manager | Cobalt Works '
                         '(fictional) | 2020–2026 (6 years of relevant work)\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Negotiated domestic hospital supply contracts.\n'
                         '- Owned cross-border tender and channel due diligence.\n'
                         '- Managed multilingual distributor teams.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business\n'
                         'CREDENTIALS\n'
                         'Medical device regulatory compliance training',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 21,
              'cv_text': 'Professional profile\n'
                         'International Medical Device Business Development Manager with 8 years of relevant '
                         'experience.\n'
                         'Selected assignments at Harbour Consulting (fictional) (2018–2026):\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Supported international trade exhibitions without contract ownership.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Biomedical Engineering.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 22,
              'cv_text': 'Qualifications: Bachelor’s degree in Business; General sales training.\n'
                         'Career history: International Medical Device Business Development Manager | Linden '
                         'Works (fictional) | 2015–2026 (11 years of relevant work).\n'
                         'Negotiated distributor contracts in multiple countries. Managed market entry under '
                         'eu mdr requirements. Led international bid submissions and assessed prospective '
                         'channel partners. Prepared handover notes for colleagues.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 23,
              'cv_text': 'Qualifications: Bachelor’s degree in Business; Medical device regulatory '
                         'compliance training.\n'
                         'Career history: International Medical Device Business Development Manager | Linden '
                         'Group (fictional) | 2025–2026 (1 years of relevant work).\n'
                         'Negotiated distributor contracts in multiple countries. Led international bid '
                         'submissions and assessed prospective channel partners. Directed European market '
                         'launch planning against MDR obligations. Managed multilingual distributor teams.',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 24,
              'cv_text': 'Career summary — International Medical Device Business Development Manager\n'
                         'Bachelor’s degree in Biomedical Engineering\n'
                         'International Medical Device Business Development Manager | Cobalt Consulting '
                         '(fictional) | 2020–2026 (6 years of relevant work)\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: General sales training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 25,
              'cv_text': 'Professional profile\n'
                         'International Medical Device Business Development Manager with 2 years of relevant '
                         'experience.\n'
                         'Selected assignments at Harbour Technologies (fictional) (2024–2026):\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Business.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 26,
              'cv_text': 'Domestic Medical Device Sales Manager | Elm Group (fictional) | 2022–2026 (4 years '
                         'of relevant work)\n'
                         'Responsibilities: Managed market entry under eu mdr requirements. Owned '
                         'cross-border tender and channel due diligence. Closed distribution agreements with '
                         'overseas medical equipment partners. Managed multilingual distributor teams.\n'
                         'Professional development: Medical device regulatory compliance training\n'
                         'University qualification: Bachelor’s degree in Biomedical Engineering',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 27,
              'cv_text': 'International Medical Device Business Development Manager\n'
                         'WORK HISTORY\n'
                         'International Medical Device Business Development Manager | Linden Works '
                         '(fictional) | 2017–2026 (9 years of relevant work)\n'
                         '- Supported international trade exhibitions without contract ownership.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Managed multilingual distributor teams.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business\n'
                         'CREDENTIALS\n'
                         'Medical device regulatory compliance training',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 28,
              'cv_text': 'Qualifications: Bachelor’s degree in Biomedical Engineering; Medical device '
                         'regulatory compliance training.\n'
                         'Career history: Domestic Medical Device Sales Manager | Juniper Services '
                         '(fictional) | 2019–2026 (7 years of relevant work).\n'
                         'Negotiated distributor contracts in multiple countries. Led international bid '
                         'submissions and assessed prospective channel partners. Managed market entry under '
                         'eu mdr requirements. Prepared handover notes for colleagues.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 29,
              'cv_text': 'Professional profile\n'
                         'International Medical Device Business Development Manager with 5 years of relevant '
                         'experience.\n'
                         'Selected assignments at Linden Consulting (fictional) (2021–2026):\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Owned cross-border tender and channel due diligence.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Academic background: Bachelor’s degree in Biomedical Engineering.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 30,
              'cv_text': 'Domestic Medical Device Sales Manager\n'
                         'WORK HISTORY\n'
                         'Domestic Medical Device Sales Manager | Harbour Technologies (fictional) | '
                         '2018–2026 (8 years of relevant work)\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Managed multilingual distributor teams.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Biomedical Engineering\n'
                         'CREDENTIALS\n'
                         'Medical device regulatory compliance training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 31,
              'cv_text': 'Career summary — Domestic Medical Device Sales Manager\n'
                         'Bachelor’s degree in Business\n'
                         'Domestic Medical Device Sales Manager | Alder Group (fictional) | 2013–2026 (13 '
                         'years of relevant work)\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 32,
              'cv_text': 'Qualifications: Bachelor’s degree in Business; Medical device regulatory '
                         'compliance training.\n'
                         'Career history: Domestic Medical Device Sales Manager | Cypress Services '
                         '(fictional) | 2018–2026 (8 years of relevant work).\n'
                         'Directed European market launch planning against MDR obligations. Negotiated '
                         'distributor contracts in multiple countries. Staffed overseas exhibitions and '
                         'passed leads to the commercial director. Managed multilingual distributor teams.',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 33,
              'cv_text': 'International Medical Device Business Development Manager | Meridian Consulting '
                         '(fictional) | 2024–2026 (2 years of relevant work)\n'
                         'Responsibilities: Supported international trade exhibitions without contract '
                         'ownership. Closed distribution agreements with overseas medical equipment '
                         'partners. Managed market entry under eu mdr requirements. Managed multilingual '
                         'distributor teams.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Business',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 34,
              'cv_text': 'Domestic Medical Device Sales Manager\n'
                         'WORK HISTORY\n'
                         'Domestic Medical Device Sales Manager | Cobalt Consulting (fictional) | 2017–2026 '
                         '(9 years of relevant work)\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Managed multilingual distributor teams.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Biomedical Engineering\n'
                         'CREDENTIALS\n'
                         'Medical device regulatory compliance training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 35,
              'cv_text': 'Career summary — International Medical Device Business Development Manager\n'
                         'Bachelor’s degree in Business\n'
                         'International Medical Device Business Development Manager | Cobalt Works '
                         '(fictional) | 2021–2026 (5 years of relevant work)\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Owned cross-border tender and channel due diligence.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 36,
              'cv_text': 'Domestic Medical Device Sales Manager\n'
                         'WORK HISTORY\n'
                         'Domestic Medical Device Sales Manager | Alder Group (fictional) | 2019–2026 (7 '
                         'years of relevant work)\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Managed multilingual distributor teams.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business\n'
                         'CREDENTIALS\n'
                         'Medical device regulatory compliance training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 37,
              'cv_text': 'Qualifications: Bachelor’s degree in Biomedical Engineering; Medical device '
                         'regulatory compliance training.\n'
                         'Career history: International Medical Device Business Development Manager | Linden '
                         'Services (fictional) | 2014–2026 (12 years of relevant work).\n'
                         'Negotiated distributor contracts in multiple countries. Owned cross-border tender '
                         'and channel due diligence. Directed European market launch planning against MDR '
                         'obligations. Managed multilingual distributor teams.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 38,
              'cv_text': 'Domestic Medical Device Sales Manager | Cobalt Services (fictional) | 2022–2026 (4 '
                         'years of relevant work)\n'
                         'Responsibilities: Prepared regional revenue forecasts for existing product lines. '
                         'Led international bid submissions and assessed prospective channel partners. '
                         'Negotiated distributor contracts in multiple countries. Coordinated internal '
                         'review meetings.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Biomedical Engineering',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 39,
              'cv_text': 'Qualifications: Bachelor’s degree in Biomedical Engineering; General sales '
                         'training.\n'
                         'Career history: Domestic Medical Device Sales Manager | Cypress Services '
                         '(fictional) | 2019–2026 (7 years of relevant work).\n'
                         'Led international bid submissions and assessed prospective channel partners. '
                         'Renewed supply agreements with hospitals in the domestic market. Prepared local '
                         'sales forecasts for regulated products. Managed multilingual distributor teams.',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 40,
              'cv_text': 'Professional profile\n'
                         'Project Support Coordinator with 2 years of relevant experience.\n'
                         'Selected assignments at Meridian Consulting (fictional) (2024–2026):\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Negotiated domestic hospital supply contracts.\n'
                         '- Prepared regional revenue forecasts for existing product lines.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Biomedical Engineering.\n'
                         'Training: General sales training.',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 41,
              'cv_text': 'International Medical Device Business Development Manager\n'
                         'WORK HISTORY\n'
                         'International Medical Device Business Development Manager | Cypress Technologies '
                         '(fictional) | 2022–2026 (4 years of relevant work)\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Prepared regional revenue forecasts for existing product lines.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business\n'
                         'CREDENTIALS\n'
                         'Medical device regulatory compliance training',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 42,
              'cv_text': 'Domestic Medical Device Sales Manager | Linden Technologies (fictional) | '
                         '2015–2026 (11 years of relevant work)\n'
                         'Responsibilities: Negotiated distributor contracts in multiple countries. Led '
                         'international bid submissions and assessed prospective channel partners. Directed '
                         'European market launch planning against MDR obligations. Managed multilingual '
                         'distributor teams.\n'
                         'Professional development: Medical device regulatory compliance training\n'
                         'University qualification: Bachelor’s degree in Biomedical Engineering',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 43,
              'cv_text': 'Career summary — International Medical Device Business Development Manager\n'
                         'Bachelor’s degree in Marketing\n'
                         'International Medical Device Business Development Manager | Meridian Services '
                         '(fictional) | 2024–2026 (2 years of relevant work)\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Negotiated domestic hospital supply contracts.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 44,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 12 years of relevant experience.\n'
                         'Selected assignments at Cypress Technologies (fictional) (2014–2026):\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Negotiated domestic hospital supply contracts.\n'
                         '- Prepared local sales forecasts for regulated products.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Marketing.\n'
                         'Training: General sales training.',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 45,
              'cv_text': 'Career summary — Operations Assistant\n'
                         'Bachelor’s degree in Biomedical Engineering\n'
                         'Operations Assistant | Alder Technologies (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         '- Negotiated domestic hospital supply contracts.\n'
                         '- Supported international trade exhibitions without contract ownership.\n'
                         '- Prepared regional revenue forecasts for existing product lines.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: General sales training',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 46,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 1 years of relevant experience.\n'
                         'Selected assignments at Meridian Group (fictional) (2025–2026):\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Academic background: Bachelor’s degree in Biomedical Engineering.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 47,
              'cv_text': 'Qualifications: Bachelor’s degree in Biomedical Engineering; Medical device '
                         'regulatory compliance training.\n'
                         'Career history: International Medical Device Business Development Manager | Elm '
                         'Works (fictional) | 2024–2026 (2 years of relevant work).\n'
                         'Prepared regional revenue forecasts for existing product lines. Negotiated '
                         'distributor contracts in multiple countries. Supported international trade '
                         'exhibitions without contract ownership. Managed multilingual distributor teams.',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 48,
              'cv_text': 'Domestic Medical Device Sales Manager | Elm Group (fictional) | 2015–2026 (11 '
                         'years of relevant work)\n'
                         'Responsibilities: Closed distribution agreements with overseas medical equipment '
                         'partners. Directed European market launch planning against MDR obligations. Led '
                         'international bid submissions and assessed prospective channel partners. '
                         'Coordinated internal review meetings.\n'
                         'Professional development: Medical device regulatory compliance training\n'
                         'University qualification: Bachelor’s degree in Marketing',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 49,
              'cv_text': 'Domestic Medical Device Sales Manager\n'
                         'WORK HISTORY\n'
                         'Domestic Medical Device Sales Manager | Linden Technologies (fictional) | '
                         '2019–2026 (7 years of relevant work)\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Owned cross-border tender and channel due diligence.\n'
                         '- Managed multilingual distributor teams.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Biomedical Engineering\n'
                         'CREDENTIALS\n'
                         'Medical device regulatory compliance training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 50,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 2 years of relevant experience.\n'
                         'Selected assignments at Cobalt Group (fictional) (2024–2026):\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Prepared local sales forecasts for regulated products.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Academic background: Bachelor’s degree in Biomedical Engineering.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 51,
              'cv_text': 'Qualifications: Bachelor’s degree in Marketing; Medical device regulatory '
                         'compliance training.\n'
                         'Career history: International Medical Device Business Development Manager | '
                         'Cypress Group (fictional) | 2024–2026 (2 years of relevant work).\n'
                         'Staffed overseas exhibitions and passed leads to the commercial director. Renewed '
                         'supply agreements with hospitals in the domestic market. Managed market entry '
                         'under eu mdr requirements. Coordinated internal review meetings.',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 52,
              'cv_text': 'Domestic Medical Device Sales Manager | Juniper Consulting (fictional) | 2014–2026 '
                         '(12 years of relevant work)\n'
                         'Responsibilities: Directed European market launch planning against MDR '
                         'obligations. Closed distribution agreements with overseas medical equipment '
                         'partners. Owned cross-border tender and channel due diligence. Coordinated '
                         'internal review meetings.\n'
                         'Professional development: Medical device regulatory compliance training\n'
                         'University qualification: Bachelor’s degree in Business',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 53,
              'cv_text': 'Professional profile\n'
                         'International Medical Device Business Development Manager with 7 years of relevant '
                         'experience.\n'
                         'Selected assignments at Linden Consulting (fictional) (2019–2026):\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Biomedical Engineering.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 54,
              'cv_text': 'Professional profile\n'
                         'International Medical Device Business Development Manager with 7 years of relevant '
                         'experience.\n'
                         'Selected assignments at Harbour Group (fictional) (2019–2026):\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Academic background: Bachelor’s degree in Biomedical Engineering.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 55,
              'cv_text': 'Career summary — Operations Assistant\n'
                         'Bachelor’s degree in Marketing\n'
                         'Operations Assistant | Alder Consulting (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         '- Supported international trade exhibitions without contract ownership.\n'
                         '- Prepared local sales forecasts for regulated products.\n'
                         '- Renewed supply agreements with hospitals in the domestic market.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: General sales training',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 56,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 9 years of relevant experience.\n'
                         'Selected assignments at Linden Technologies (fictional) (2017–2026):\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Academic background: Bachelor’s degree in Business.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 57,
              'cv_text': 'Qualifications: Bachelor’s degree in Business; Medical device regulatory '
                         'compliance training.\n'
                         'Career history: International Medical Device Business Development Manager | '
                         'Harbour Technologies (fictional) | 2023–2026 (3 years of relevant work).\n'
                         'Negotiated distributor contracts in multiple countries. Owned cross-border tender '
                         'and channel due diligence. Directed European market launch planning against MDR '
                         'obligations. Managed multilingual distributor teams.',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 58,
              'cv_text': 'Career summary — International Medical Device Business Development Manager\n'
                         'Bachelor’s degree in Biomedical Engineering\n'
                         'International Medical Device Business Development Manager | Elm Group (fictional) '
                         '| 2014–2026 (12 years of relevant work)\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 59,
              'cv_text': 'Domestic Medical Device Sales Manager | Cobalt Works (fictional) | 2017–2026 (9 '
                         'years of relevant work)\n'
                         'Responsibilities: Negotiated distributor contracts in multiple countries. Led '
                         'international bid submissions and assessed prospective channel partners. Directed '
                         'European market launch planning against MDR obligations. Managed multilingual '
                         'distributor teams.\n'
                         'Professional development: Medical device regulatory compliance training\n'
                         'University qualification: Bachelor’s degree in Biomedical Engineering',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 60,
              'cv_text': 'Professional profile\n'
                         'International Medical Device Business Development Manager with 8 years of relevant '
                         'experience.\n'
                         'Selected assignments at Meridian Consulting (fictional) (2018–2026):\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Academic background: Bachelor’s degree in Business.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 61,
              'cv_text': 'Domestic Medical Device Sales Manager | Harbour Consulting (fictional) | 2023–2026 '
                         '(3 years of relevant work)\n'
                         'Responsibilities: Negotiated distributor contracts in multiple countries. '
                         'Supported international trade exhibitions without contract ownership. Prepared '
                         'local sales forecasts for regulated products. Managed multilingual distributor '
                         'teams.\n'
                         'Professional development: Medical device regulatory compliance training\n'
                         'University qualification: Bachelor’s degree in Biomedical Engineering',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 62,
              'cv_text': 'Domestic Medical Device Sales Manager | Meridian Technologies (fictional) | '
                         '2024–2026 (2 years of relevant work)\n'
                         'Responsibilities: Prepared regional revenue forecasts for existing product lines. '
                         'Renewed supply agreements with hospitals in the domestic market. Supported '
                         'international trade exhibitions without contract ownership. Coordinated internal '
                         'review meetings.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Business',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 63,
              'cv_text': 'Domestic Medical Device Sales Manager | Harbour Technologies (fictional) | '
                         '2024–2026 (2 years of relevant work)\n'
                         'Responsibilities: Prepared regional revenue forecasts for existing product lines. '
                         'Supported international trade exhibitions without contract ownership. Renewed '
                         'supply agreements with hospitals in the domestic market. Coordinated internal '
                         'review meetings.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Business',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 64,
              'cv_text': 'Project Support Coordinator | Meridian Services (fictional) | 2016–2026 (10 years '
                         'of relevant work)\n'
                         'Responsibilities: Renewed supply agreements with hospitals in the domestic market. '
                         'Prepared regional revenue forecasts for existing product lines. Staffed overseas '
                         'exhibitions and passed leads to the commercial director. Maintained weekly '
                         'progress records.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Marketing',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 65,
              'cv_text': 'Professional profile\n'
                         'Project Support Coordinator with 7 years of relevant experience.\n'
                         'Selected assignments at Meridian Technologies (fictional) (2019–2026):\n'
                         '- Prepared regional revenue forecasts for existing product lines.\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Negotiated domestic hospital supply contracts.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Academic background: Bachelor’s degree in Marketing.\n'
                         'Training: General sales training.',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 66,
              'cv_text': 'Operations Assistant\n'
                         'WORK HISTORY\n'
                         'Operations Assistant | Elm Group (fictional) | 2023–2026 (3 years of relevant '
                         'work)\n'
                         '- Renewed supply agreements with hospitals in the domestic market.\n'
                         '- Supported international trade exhibitions without contract ownership.\n'
                         '- Prepared regional revenue forecasts for existing product lines.\n'
                         '- Managed multilingual distributor teams.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Biomedical Engineering\n'
                         'CREDENTIALS\n'
                         'General sales training',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 67,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 12 years of relevant experience.\n'
                         'Selected assignments at Juniper Works (fictional) (2014–2026):\n'
                         '- Supported international trade exhibitions without contract ownership.\n'
                         '- Prepared regional revenue forecasts for existing product lines.\n'
                         '- Renewed supply agreements with hospitals in the domestic market.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Academic background: Bachelor’s degree in Marketing.\n'
                         'Training: General sales training.',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 68,
              'cv_text': 'Domestic Medical Device Sales Manager\n'
                         'WORK HISTORY\n'
                         'Domestic Medical Device Sales Manager | Alder Works (fictional) | 2017–2026 (9 '
                         'years of relevant work)\n'
                         '- Renewed supply agreements with hospitals in the domestic market.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business\n'
                         'CREDENTIALS\n'
                         'Medical device regulatory compliance training',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 69,
              'cv_text': 'Professional profile\n'
                         'International Medical Device Business Development Manager with 12 years of '
                         'relevant experience.\n'
                         'Selected assignments at Alder Consulting (fictional) (2014–2026):\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Marketing.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 70,
              'cv_text': 'Career summary — International Medical Device Business Development Manager\n'
                         'Bachelor’s degree in Marketing\n'
                         'International Medical Device Business Development Manager | Harbour Services '
                         '(fictional) | 2018–2026 (8 years of relevant work)\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 71,
              'cv_text': 'Career summary — Domestic Medical Device Sales Manager\n'
                         'Bachelor’s degree in Business\n'
                         'Domestic Medical Device Sales Manager | Cobalt Works (fictional) | 2023–2026 (3 '
                         'years of relevant work)\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 72,
              'cv_text': 'International Medical Device Business Development Manager | Elm Group (fictional) '
                         '| 2014–2026 (12 years of relevant work)\n'
                         'Responsibilities: Owned cross-border tender and channel due diligence. Directed '
                         'European market launch planning against MDR obligations. Closed distribution '
                         'agreements with overseas medical equipment partners. Coordinated internal review '
                         'meetings.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Biomedical Engineering',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 73,
              'cv_text': 'Qualifications: Bachelor’s degree in Biomedical Engineering; General sales '
                         'training.\n'
                         'Career history: International Medical Device Business Development Manager | Alder '
                         'Services (fictional) | 2025–2026 (1 years of relevant work).\n'
                         'Negotiated domestic hospital supply contracts. Led international bid submissions '
                         'and assessed prospective channel partners. Directed European market launch '
                         'planning against MDR obligations. Prepared handover notes for colleagues.',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 74,
              'cv_text': 'Career summary — International Medical Device Business Development Manager\n'
                         'Bachelor’s degree in Biomedical Engineering\n'
                         'International Medical Device Business Development Manager | Harbour Consulting '
                         '(fictional) | 2016–2026 (10 years of relevant work)\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 75,
              'cv_text': 'Domestic Medical Device Sales Manager | Linden Works (fictional) | 2022–2026 (4 '
                         'years of relevant work)\n'
                         'Responsibilities: Negotiated domestic hospital supply contracts. Prepared regional '
                         'revenue forecasts for existing product lines. Staffed overseas exhibitions and '
                         'passed leads to the commercial director. Coordinated internal review meetings.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Marketing',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 76,
              'cv_text': 'Operations Assistant | Linden Consulting (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         'Responsibilities: Renewed supply agreements with hospitals in the domestic market. '
                         'Staffed overseas exhibitions and passed leads to the commercial director. Prepared '
                         'local sales forecasts for regulated products. Managed multilingual distributor '
                         'teams.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Marketing',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 77,
              'cv_text': 'Qualifications: Bachelor’s degree in Biomedical Engineering; General sales '
                         'training.\n'
                         'Career history: Domestic Medical Device Sales Manager | Cypress Works (fictional) '
                         '| 2016–2026 (10 years of relevant work).\n'
                         'Led international bid submissions and assessed prospective channel partners. '
                         'Prepared regional revenue forecasts for existing product lines. Negotiated '
                         'domestic hospital supply contracts. Coordinated internal review meetings.',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 78,
              'cv_text': 'International Medical Device Business Development Manager\n'
                         'WORK HISTORY\n'
                         'International Medical Device Business Development Manager | Harbour Works '
                         '(fictional) | 2025–2026 (1 years of relevant work)\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Prepared local sales forecasts for regulated products.\n'
                         '- Supported international trade exhibitions without contract ownership.\n'
                         '- Managed multilingual distributor teams.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business\n'
                         'CREDENTIALS\n'
                         'Medical device regulatory compliance training',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 79,
              'cv_text': 'Qualifications: Bachelor’s degree in Business; General sales training.\n'
                         'Career history: Domestic Medical Device Sales Manager | Elm Works (fictional) | '
                         '2015–2026 (11 years of relevant work).\n'
                         'Owned cross-border tender and channel due diligence. Prepared local sales '
                         'forecasts for regulated products. Renewed supply agreements with hospitals in the '
                         'domestic market. Managed multilingual distributor teams.',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 80,
              'cv_text': 'Career summary — International Medical Device Business Development Manager\n'
                         'Bachelor’s degree in Business\n'
                         'International Medical Device Business Development Manager | Elm Consulting '
                         '(fictional) | 2025–2026 (1 years of relevant work)\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Renewed supply agreements with hospitals in the domestic market.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 81,
              'cv_text': 'Career summary — Project Support Coordinator\n'
                         'Bachelor’s degree in Marketing\n'
                         'Project Support Coordinator | Linden Works (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Prepared regional revenue forecasts for existing product lines.\n'
                         '- Supported international trade exhibitions without contract ownership.\n'
                         '- Negotiated domestic hospital supply contracts.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: General sales training',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 82,
              'cv_text': 'International Medical Device Business Development Manager | Elm Consulting '
                         '(fictional) | 2013–2026 (13 years of relevant work)\n'
                         'Responsibilities: Directed European market launch planning against MDR '
                         'obligations. Led international bid submissions and assessed prospective channel '
                         'partners. Closed distribution agreements with overseas medical equipment partners. '
                         'Managed multilingual distributor teams.\n'
                         'Professional development: Medical device regulatory compliance training\n'
                         'University qualification: Bachelor’s degree in Biomedical Engineering',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 83,
              'cv_text': 'Domestic Medical Device Sales Manager | Cypress Services (fictional) | 2019–2026 '
                         '(7 years of relevant work)\n'
                         'Responsibilities: Renewed supply agreements with hospitals in the domestic market. '
                         'Prepared regional revenue forecasts for existing product lines. Staffed overseas '
                         'exhibitions and passed leads to the commercial director. Managed multilingual '
                         'distributor teams.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Marketing',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 84,
              'cv_text': 'Domestic Medical Device Sales Manager\n'
                         'WORK HISTORY\n'
                         'Domestic Medical Device Sales Manager | Elm Services (fictional) | 2021–2026 (5 '
                         'years of relevant work)\n'
                         '- Renewed supply agreements with hospitals in the domestic market.\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Prepared local sales forecasts for regulated products.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business\n'
                         'CREDENTIALS\n'
                         'General sales training',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 85,
              'cv_text': 'Career summary — International Medical Device Business Development Manager\n'
                         'Bachelor’s degree in Marketing\n'
                         'International Medical Device Business Development Manager | Elm Services '
                         '(fictional) | 2017–2026 (9 years of relevant work)\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Owned cross-border tender and channel due diligence.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 86,
              'cv_text': 'Professional profile\n'
                         'International Medical Device Business Development Manager with 5 years of relevant '
                         'experience.\n'
                         'Selected assignments at Juniper Technologies (fictional) (2021–2026):\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Owned cross-border tender and channel due diligence.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Academic background: Bachelor’s degree in Business.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 87,
              'cv_text': 'Qualifications: Bachelor’s degree in Marketing; Medical device regulatory '
                         'compliance training.\n'
                         'Career history: International Medical Device Business Development Manager | Cobalt '
                         'Group (fictional) | 2022–2026 (4 years of relevant work).\n'
                         'Negotiated domestic hospital supply contracts. Prepared local sales forecasts for '
                         'regulated products. Led international bid submissions and assessed prospective '
                         'channel partners. Managed multilingual distributor teams.',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 88,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 4 years of relevant experience.\n'
                         'Selected assignments at Cypress Works (fictional) (2022–2026):\n'
                         '- Prepared local sales forecasts for regulated products.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Renewed supply agreements with hospitals in the domestic market.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Marketing.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 89,
              'cv_text': 'Career summary — International Medical Device Business Development Manager\n'
                         'Bachelor’s degree in Marketing\n'
                         'International Medical Device Business Development Manager | Elm Technologies '
                         '(fictional) | 2016–2026 (10 years of relevant work)\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Supported international trade exhibitions without contract ownership.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: General sales training',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 90,
              'cv_text': 'Professional profile\n'
                         'Operations Assistant with 5 years of relevant experience.\n'
                         'Selected assignments at Alder Group (fictional) (2021–2026):\n'
                         '- Negotiated domestic hospital supply contracts.\n'
                         '- Prepared local sales forecasts for regulated products.\n'
                         '- Supported international trade exhibitions without contract ownership.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Marketing.\n'
                         'Training: General sales training.',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 91,
              'cv_text': 'Domestic Medical Device Sales Manager\n'
                         'WORK HISTORY\n'
                         'Domestic Medical Device Sales Manager | Alder Technologies (fictional) | 2022–2026 '
                         '(4 years of relevant work)\n'
                         '- Renewed supply agreements with hospitals in the domestic market.\n'
                         '- Supported international trade exhibitions without contract ownership.\n'
                         '- Prepared regional revenue forecasts for existing product lines.\n'
                         '- Managed multilingual distributor teams.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Marketing\n'
                         'CREDENTIALS\n'
                         'General sales training',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 92,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 4 years of relevant experience.\n'
                         'Selected assignments at Linden Technologies (fictional) (2022–2026):\n'
                         '- Managed market entry under eu mdr requirements.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Biomedical Engineering.\n'
                         'Training: Medical device regulatory compliance training.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 93,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 1 years of relevant experience.\n'
                         'Selected assignments at Linden Group (fictional) (2025–2026):\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Prepared local sales forecasts for regulated products.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Business.\n'
                         'Training: General sales training.',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 94,
              'cv_text': 'Professional profile\n'
                         'International Medical Device Business Development Manager with 6 years of relevant '
                         'experience.\n'
                         'Selected assignments at Cypress Technologies (fictional) (2020–2026):\n'
                         '- Led international bid submissions and assessed prospective channel partners.\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Business.\n'
                         'Training: General sales training.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 95,
              'cv_text': 'Career summary — International Medical Device Business Development Manager\n'
                         'Bachelor’s degree in Marketing\n'
                         'International Medical Device Business Development Manager | Alder Consulting '
                         '(fictional) | 2019–2026 (7 years of relevant work)\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Closed distribution agreements with overseas medical equipment partners.\n'
                         '- Owned cross-border tender and channel due diligence.\n'
                         '- Managed multilingual distributor teams.\n'
                         'Certification / training: Medical device regulatory compliance training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 96,
              'cv_text': 'International Medical Device Business Development Manager | Elm Consulting '
                         '(fictional) | 2018–2026 (8 years of relevant work)\n'
                         'Responsibilities: Owned cross-border tender and channel due diligence. Closed '
                         'distribution agreements with overseas medical equipment partners. Managed market '
                         'entry under eu mdr requirements. Coordinated internal review meetings.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Business',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 97,
              'cv_text': 'Professional profile\n'
                         'Domestic Medical Device Sales Manager with 1 years of relevant experience.\n'
                         'Selected assignments at Harbour Works (fictional) (2025–2026):\n'
                         '- Negotiated distributor contracts in multiple countries.\n'
                         '- Staffed overseas exhibitions and passed leads to the commercial director.\n'
                         '- Directed European market launch planning against MDR obligations.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Business.\n'
                         'Training: General sales training.',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 98,
              'cv_text': 'Qualifications: Bachelor’s degree in Biomedical Engineering; Medical device '
                         'regulatory compliance training.\n'
                         'Career history: Domestic Medical Device Sales Manager | Meridian Group (fictional) '
                         '| 2015–2026 (11 years of relevant work).\n'
                         'Managed market entry under eu mdr requirements. Negotiated distributor contracts '
                         'in multiple countries. Led international bid submissions and assessed prospective '
                         'channel partners. Prepared handover notes for colleagues.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 99,
              'cv_text': 'Qualifications: Bachelor’s degree in Business; Medical device regulatory '
                         'compliance training.\n'
                         'Career history: Domestic Medical Device Sales Manager | Linden Group (fictional) | '
                         '2021–2026 (5 years of relevant work).\n'
                         'Negotiated distributor contracts in multiple countries. Led international bid '
                         'submissions and assessed prospective channel partners. Directed European market '
                         'launch planning against MDR obligations. Managed multilingual distributor teams.',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 100,
              'cv_text': 'Domestic Medical Device Sales Manager | Alder Technologies (fictional) | 2024–2026 '
                         '(2 years of relevant work)\n'
                         'Responsibilities: Prepared regional revenue forecasts for existing product lines. '
                         'Renewed supply agreements with hospitals in the domestic market. Staffed overseas '
                         'exhibitions and passed leads to the commercial director. Managed multilingual '
                         'distributor teams.\n'
                         'Professional development: General sales training\n'
                         'University qualification: Bachelor’s degree in Business',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False}]},
 4: {'title': 'Cloud Security Engineer',
     'job_description': 'Cloud Security Engineer\n'
                        'Required: degree in Computer Science or Cybersecurity; 5+ years of relevant '
                        'experience; CISSP. Demonstrated hands-on responsibility for: implemented AWS '
                        'organization-wide IAM least privilege controls; led cloud incident containment and '
                        'forensic investigation; deployed and tuned cloud threat detection controls. '
                        'Preferred: automated security compliance evidence.',
     'cvs': [{'cv_id': 1,
              'cv_text': 'Cloud Security Engineer | Cypress Consulting (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         'Responsibilities: Monitored cloud availability alerts and escalated security '
                         'events. Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges. Deployed and tuned cloud threat detection controls. Automated security '
                         'compliance evidence.\n'
                         'Professional development: AWS Solutions Architect Associate\n'
                         'University qualification: Bachelor’s degree in Information Systems',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 2,
              'cv_text': 'Cloud Security Engineer | Cypress Services (fictional) | 2014–2026 (12 years of '
                         'relevant work)\n'
                         'Responsibilities: Led cloud incident containment and forensic investigation. '
                         'Deployed and tuned cloud threat detection controls. Implemented aws '
                         'organization-wide iam least privilege controls. Automated security compliance '
                         'evidence.\n'
                         'Professional development: CISSP\n'
                         'University qualification: Bachelor’s degree in Information Systems',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 3,
              'cv_text': 'Cloud Infrastructure Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Infrastructure Engineer | Meridian Technologies (fictional) | 2017–2026 (9 '
                         'years of relevant work)\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Information Systems\n'
                         'CREDENTIALS\n'
                         'AWS Solutions Architect Associate',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 4,
              'cv_text': 'Operations Assistant | Harbour Services (fictional) | 2024–2026 (2 years of '
                         'relevant work)\n'
                         'Responsibilities: Created cloud user roles from security-approved templates. '
                         'Escalated infrastructure alerts to the incident response team. Maintained '
                         'dashboards for service uptime and resource utilisation. Maintained weekly progress '
                         'records.\n'
                         'Professional development: AWS Solutions Architect Associate\n'
                         'University qualification: Bachelor’s degree in Information Systems',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 5,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; CISSP.\n'
                         'Career history: Cloud Security Engineer | Cobalt Services (fictional) | 2021–2026 '
                         '(5 years of relevant work).\n'
                         'Rolled out and calibrated cloud-native detection rules for suspicious activity. '
                         'Implemented aws organization-wide iam least privilege controls. Directed '
                         'investigation and containment of compromised cloud workloads. Prepared handover '
                         'notes for colleagues.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 6,
              'cv_text': 'Professional profile\n'
                         'Cloud Security Engineer with 4 years of relevant experience.\n'
                         'Selected assignments at Cobalt Services (fictional) (2022–2026):\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Escalated infrastructure alerts to the incident response team.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Information Systems.\n'
                         'Training: CISSP.',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 7,
              'cv_text': 'Cloud Infrastructure Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Infrastructure Engineer | Harbour Services (fictional) | 2024–2026 (2 years '
                         'of relevant work)\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 8,
              'cv_text': 'Professional profile\n'
                         'Cloud Security Engineer with 1 years of relevant experience.\n'
                         'Selected assignments at Harbour Technologies (fictional) (2025–2026):\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: CISSP.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 9,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 10 years of relevant experience.\n'
                         'Selected assignments at Juniper Consulting (fictional) (2016–2026):\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Information Systems.\n'
                         'Training: AWS Solutions Architect Associate.',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 10,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'Cloud Infrastructure Engineer | Meridian Works (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: CISSP',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 11,
              'cv_text': 'Cloud Security Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Security Engineer | Harbour Services (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'CREDENTIALS\n'
                         'AWS Solutions Architect Associate',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 12,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'Cloud Infrastructure Engineer | Juniper Group (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: CISSP',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 13,
              'cv_text': 'Cloud Infrastructure Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Infrastructure Engineer | Harbour Services (fictional) | 2021–2026 (5 years '
                         'of relevant work)\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'CREDENTIALS\n'
                         'AWS Solutions Architect Associate',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 14,
              'cv_text': 'Cloud Infrastructure Engineer | Linden Consulting (fictional) | 2022–2026 (4 years '
                         'of relevant work)\n'
                         'Responsibilities: Deployed and tuned cloud threat detection controls. Directed '
                         'investigation and containment of compromised cloud workloads. Redesigned identity '
                         'permissions across AWS accounts to eliminate excessive privileges. Automated '
                         'security compliance evidence.\n'
                         'Professional development: CISSP\n'
                         'University qualification: Bachelor’s degree in Cybersecurity',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 15,
              'cv_text': 'Cloud Infrastructure Engineer | Elm Group (fictional) | 2014–2026 (12 years of '
                         'relevant work)\n'
                         'Responsibilities: Rolled out and calibrated cloud-native detection rules for '
                         'suspicious activity. Redesigned identity permissions across AWS accounts to '
                         'eliminate excessive privileges. Escalated infrastructure alerts to the incident '
                         'response team. Maintained weekly progress records.\n'
                         'Professional development: AWS Solutions Architect Associate\n'
                         'University qualification: Bachelor’s degree in Information Systems',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 16,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'Cloud Infrastructure Engineer | Alder Works (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: CISSP',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 17,
              'cv_text': 'Qualifications: Bachelor’s degree in Information Systems; CISSP.\n'
                         'Career history: Cloud Infrastructure Engineer | Alder Services (fictional) | '
                         '2020–2026 (6 years of relevant work).\n'
                         'Implemented aws organization-wide iam least privilege controls. Deployed and tuned '
                         'cloud threat detection controls. Led cloud incident containment and forensic '
                         'investigation. Prepared handover notes for colleagues.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 18,
              'cv_text': 'Cloud Security Engineer | Alder Services (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         'Responsibilities: Redesigned identity permissions across AWS accounts to eliminate '
                         'excessive privileges. Led cloud incident containment and forensic investigation. '
                         'Rolled out and calibrated cloud-native detection rules for suspicious activity. '
                         'Coordinated internal review meetings.\n'
                         'Professional development: CISSP\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 19,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; CISSP.\n'
                         'Career history: Cloud Security Engineer | Alder Works (fictional) | 2023–2026 (3 '
                         'years of relevant work).\n'
                         'Led cloud incident containment and forensic investigation. Redesigned identity '
                         'permissions across AWS accounts to eliminate excessive privileges. Deployed and '
                         'tuned cloud threat detection controls. Automated security compliance evidence.',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 20,
              'cv_text': 'Career summary — Cloud Security Engineer\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'Cloud Security Engineer | Harbour Consulting (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Maintained dashboards for service uptime and resource utilisation.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: AWS Solutions Architect Associate',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 21,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; CISSP.\n'
                         'Career history: Cloud Security Engineer | Cypress Consulting (fictional) | '
                         '2015–2026 (11 years of relevant work).\n'
                         'Directed investigation and containment of compromised cloud workloads. Deployed '
                         'and tuned cloud threat detection controls. Implemented aws organization-wide iam '
                         'least privilege controls. Automated security compliance evidence.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 22,
              'cv_text': 'Professional profile\n'
                         'Cloud Security Engineer with 9 years of relevant experience.\n'
                         'Selected assignments at Harbour Works (fictional) (2017–2026):\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Cybersecurity.\n'
                         'Training: CISSP.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 23,
              'cv_text': 'Professional profile\n'
                         'Operations Assistant with 3 years of relevant experience.\n'
                         'Selected assignments at Juniper Services (fictional) (2023–2026):\n'
                         '- Escalated infrastructure alerts to the incident response team.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Information Systems.\n'
                         'Training: AWS Solutions Architect Associate.',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 24,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 3 years of relevant experience.\n'
                         'Selected assignments at Elm Works (fictional) (2023–2026):\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: AWS Solutions Architect Associate.',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 25,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 5 years of relevant experience.\n'
                         'Selected assignments at Linden Services (fictional) (2021–2026):\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Cybersecurity.\n'
                         'Training: CISSP.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 26,
              'cv_text': 'Operations Assistant | Meridian Consulting (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         'Responsibilities: Maintained dashboards for service uptime and resource '
                         'utilisation. Monitored cloud availability alerts and escalated security events. '
                         'Created cloud user roles from security-approved templates. Automated security '
                         'compliance evidence.\n'
                         'Professional development: AWS Solutions Architect Associate\n'
                         'University qualification: Bachelor’s degree in Information Systems',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 27,
              'cv_text': 'Cloud Infrastructure Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Infrastructure Engineer | Cypress Services (fictional) | 2022–2026 (4 years '
                         'of relevant work)\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 28,
              'cv_text': 'Career summary — Cloud Security Engineer\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'Cloud Security Engineer | Juniper Consulting (fictional) | 2025–2026 (1 years of '
                         'relevant work)\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: AWS Solutions Architect Associate',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 29,
              'cv_text': 'Qualifications: Bachelor’s degree in Cybersecurity; CISSP.\n'
                         'Career history: Cloud Infrastructure Engineer | Cypress Technologies (fictional) | '
                         '2017–2026 (9 years of relevant work).\n'
                         'Rolled out and calibrated cloud-native detection rules for suspicious activity. '
                         'Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges. Directed investigation and containment of compromised cloud workloads. '
                         'Coordinated internal review meetings.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 30,
              'cv_text': 'Cloud Infrastructure Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Infrastructure Engineer | Alder Consulting (fictional) | 2018–2026 (8 years '
                         'of relevant work)\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Automated security compliance evidence.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 31,
              'cv_text': 'Cloud Security Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Security Engineer | Harbour Consulting (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 32,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'Cloud Infrastructure Engineer | Elm Services (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Escalated infrastructure alerts to the incident response team.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: AWS Solutions Architect Associate',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 33,
              'cv_text': 'Cloud Infrastructure Engineer | Linden Group (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         'Responsibilities: Implemented aws organization-wide iam least privilege controls. '
                         'Directed investigation and containment of compromised cloud workloads. Deployed '
                         'and tuned cloud threat detection controls. Maintained weekly progress records.\n'
                         'Professional development: CISSP\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 34,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'Cloud Infrastructure Engineer | Harbour Works (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: CISSP',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 35,
              'cv_text': 'Professional profile\n'
                         'Cloud Security Engineer with 1 years of relevant experience.\n'
                         'Selected assignments at Alder Works (fictional) (2025–2026):\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Cybersecurity.\n'
                         'Training: CISSP.',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 36,
              'cv_text': 'Professional profile\n'
                         'Operations Assistant with 8 years of relevant experience.\n'
                         'Selected assignments at Linden Group (fictional) (2018–2026):\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Information Systems.\n'
                         'Training: AWS Solutions Architect Associate.',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 37,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'Cloud Infrastructure Engineer | Harbour Services (fictional) | 2014–2026 (12 years '
                         'of relevant work)\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: CISSP',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 38,
              'cv_text': 'Qualifications: Bachelor’s degree in Information Systems; AWS Solutions Architect '
                         'Associate.\n'
                         'Career history: Project Support Coordinator | Meridian Works (fictional) | '
                         '2025–2026 (1 years of relevant work).\n'
                         'Provisioned aws iam roles using existing policies. Escalated infrastructure alerts '
                         'to the incident response team. Maintained dashboards for service uptime and '
                         'resource utilisation. Prepared handover notes for colleagues.',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 39,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; CISSP.\n'
                         'Career history: Cloud Infrastructure Engineer | Meridian Consulting (fictional) | '
                         '2014–2026 (12 years of relevant work).\n'
                         'Led cloud incident containment and forensic investigation. Redesigned identity '
                         'permissions across AWS accounts to eliminate excessive privileges. Maintained '
                         'cloud monitoring dashboards. Coordinated internal review meetings.',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 40,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Information Systems\n'
                         'Cloud Infrastructure Engineer | Cobalt Consulting (fictional) | 2020–2026 (6 years '
                         'of relevant work)\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: AWS Solutions Architect Associate',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 41,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 3 years of relevant experience.\n'
                         'Selected assignments at Linden Services (fictional) (2023–2026):\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Escalated infrastructure alerts to the incident response team.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: AWS Solutions Architect Associate.',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 42,
              'cv_text': 'Qualifications: Bachelor’s degree in Cybersecurity; CISSP.\n'
                         'Career history: Cloud Security Engineer | Cypress Services (fictional) | 2019–2026 '
                         '(7 years of relevant work).\n'
                         'Led cloud incident containment and forensic investigation. Redesigned identity '
                         'permissions across AWS accounts to eliminate excessive privileges. Deployed and '
                         'tuned cloud threat detection controls. Automated security compliance evidence.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 43,
              'cv_text': 'Cloud Security Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Security Engineer | Linden Consulting (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Information Systems\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 44,
              'cv_text': 'Career summary — Project Support Coordinator\n'
                         'Bachelor’s degree in Information Systems\n'
                         'Project Support Coordinator | Harbour Consulting (fictional) | 2023–2026 (3 years '
                         'of relevant work)\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Maintained dashboards for service uptime and resource utilisation.\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: AWS Solutions Architect Associate',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 45,
              'cv_text': 'Professional profile\n'
                         'Operations Assistant with 12 years of relevant experience.\n'
                         'Selected assignments at Elm Services (fictional) (2014–2026):\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Maintained dashboards for service uptime and resource utilisation.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Information Systems.\n'
                         'Training: AWS Solutions Architect Associate.',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 46,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Cloud Infrastructure Engineer | Harbour Group (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: CISSP',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 47,
              'cv_text': 'Qualifications: Bachelor’s degree in Cybersecurity; CISSP.\n'
                         'Career history: Cloud Security Engineer | Juniper Works (fictional) | 2019–2026 (7 '
                         'years of relevant work).\n'
                         'Rolled out and calibrated cloud-native detection rules for suspicious activity. '
                         'Directed investigation and containment of compromised cloud workloads. Redesigned '
                         'identity permissions across AWS accounts to eliminate excessive privileges. '
                         'Prepared handover notes for colleagues.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 48,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Cloud Infrastructure Engineer | Linden Technologies (fictional) | 2021–2026 (5 '
                         'years of relevant work)\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: AWS Solutions Architect Associate',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 49,
              'cv_text': 'Qualifications: Bachelor’s degree in Cybersecurity; AWS Solutions Architect '
                         'Associate.\n'
                         'Career history: Cloud Security Engineer | Cobalt Technologies (fictional) | '
                         '2019–2026 (7 years of relevant work).\n'
                         'Implemented aws organization-wide iam least privilege controls. Maintained cloud '
                         'monitoring dashboards. Escalated infrastructure alerts to the incident response '
                         'team. Automated security compliance evidence.',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 50,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; AWS Solutions Architect '
                         'Associate.\n'
                         'Career history: Cloud Infrastructure Engineer | Juniper Works (fictional) | '
                         '2024–2026 (2 years of relevant work).\n'
                         'Provisioned aws iam roles using existing policies. Maintained cloud monitoring '
                         'dashboards. Escalated infrastructure alerts to the incident response team. '
                         'Automated security compliance evidence.',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 51,
              'cv_text': 'Cloud Infrastructure Engineer | Linden Works (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         'Responsibilities: Maintained dashboards for service uptime and resource '
                         'utilisation. Escalated infrastructure alerts to the incident response team. '
                         'Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges. Prepared handover notes for colleagues.\n'
                         'Professional development: AWS Solutions Architect Associate\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 52,
              'cv_text': 'Professional profile\n'
                         'Operations Assistant with 3 years of relevant experience.\n'
                         'Selected assignments at Juniper Group (fictional) (2023–2026):\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Information Systems.\n'
                         'Training: AWS Solutions Architect Associate.',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 53,
              'cv_text': 'Career summary — Cloud Security Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Cloud Security Engineer | Juniper Group (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: CISSP',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 54,
              'cv_text': 'Cloud Infrastructure Engineer | Cypress Works (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         'Responsibilities: Led cloud incident containment and forensic investigation. '
                         'Deployed and tuned cloud threat detection controls. Created cloud user roles from '
                         'security-approved templates. Automated security compliance evidence.\n'
                         'Professional development: AWS Solutions Architect Associate\n'
                         'University qualification: Bachelor’s degree in Cybersecurity',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 55,
              'cv_text': 'Professional profile\n'
                         'Project Support Coordinator with 2 years of relevant experience.\n'
                         'Selected assignments at Harbour Consulting (fictional) (2024–2026):\n'
                         '- Maintained dashboards for service uptime and resource utilisation.\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Cybersecurity.\n'
                         'Training: AWS Solutions Architect Associate.',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 56,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 7 years of relevant experience.\n'
                         'Selected assignments at Harbour Consulting (fictional) (2019–2026):\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: AWS Solutions Architect Associate.',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 57,
              'cv_text': 'Career summary — Cloud Security Engineer\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'Cloud Security Engineer | Elm Services (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: CISSP',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 58,
              'cv_text': 'Career summary — Project Support Coordinator\n'
                         'Bachelor’s degree in Information Systems\n'
                         'Project Support Coordinator | Elm Technologies (fictional) | 2020–2026 (6 years of '
                         'relevant work)\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Maintained dashboards for service uptime and resource utilisation.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: AWS Solutions Architect Associate',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 59,
              'cv_text': 'Qualifications: Bachelor’s degree in Cybersecurity; AWS Solutions Architect '
                         'Associate.\n'
                         'Career history: Cloud Security Engineer | Alder Services (fictional) | 2016–2026 '
                         '(10 years of relevant work).\n'
                         'Monitored cloud availability alerts and escalated security events. Rolled out and '
                         'calibrated cloud-native detection rules for suspicious activity. Provisioned aws '
                         'iam roles using existing policies. Maintained weekly progress records.',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 60,
              'cv_text': 'Career summary — Cloud Security Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Cloud Security Engineer | Linden Works (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: CISSP',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 61,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Cloud Infrastructure Engineer | Meridian Group (fictional) | 2020–2026 (6 years of '
                         'relevant work)\n'
                         '- Maintained dashboards for service uptime and resource utilisation.\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: AWS Solutions Architect Associate',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 62,
              'cv_text': 'Cloud Infrastructure Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Infrastructure Engineer | Cobalt Services (fictional) | 2025–2026 (1 years '
                         'of relevant work)\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Automated security compliance evidence.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'CREDENTIALS\n'
                         'AWS Solutions Architect Associate',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 63,
              'cv_text': 'Career summary — Cloud Security Engineer\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'Cloud Security Engineer | Cypress Group (fictional) | 2025–2026 (1 years of '
                         'relevant work)\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: AWS Solutions Architect Associate',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 64,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 12 years of relevant experience.\n'
                         'Selected assignments at Alder Consulting (fictional) (2014–2026):\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: CISSP.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 65,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 10 years of relevant experience.\n'
                         'Selected assignments at Linden Consulting (fictional) (2016–2026):\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Cybersecurity.\n'
                         'Training: CISSP.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 66,
              'cv_text': 'Cloud Security Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Security Engineer | Linden Works (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 67,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 12 years of relevant experience.\n'
                         'Selected assignments at Elm Group (fictional) (2014–2026):\n'
                         '- Escalated infrastructure alerts to the incident response team.\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Information Systems.\n'
                         'Training: AWS Solutions Architect Associate.',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 68,
              'cv_text': 'Qualifications: Bachelor’s degree in Cybersecurity; CISSP.\n'
                         'Career history: Cloud Security Engineer | Cypress Technologies (fictional) | '
                         '2025–2026 (1 years of relevant work).\n'
                         'Directed investigation and containment of compromised cloud workloads. Maintained '
                         'dashboards for service uptime and resource utilisation. Created cloud user roles '
                         'from security-approved templates. Maintained weekly progress records.',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 69,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 12 years of relevant experience.\n'
                         'Selected assignments at Cypress Consulting (fictional) (2014–2026):\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Cybersecurity.\n'
                         'Training: CISSP.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 70,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 9 years of relevant experience.\n'
                         'Selected assignments at Meridian Technologies (fictional) (2017–2026):\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Cybersecurity.\n'
                         'Training: CISSP.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 71,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; CISSP.\n'
                         'Career history: Cloud Infrastructure Engineer | Linden Consulting (fictional) | '
                         '2019–2026 (7 years of relevant work).\n'
                         'Implemented aws organization-wide iam least privilege controls. Directed '
                         'investigation and containment of compromised cloud workloads. Deployed and tuned '
                         'cloud threat detection controls. Maintained weekly progress records.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 72,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Cloud Infrastructure Engineer | Alder Technologies (fictional) | 2025–2026 (1 '
                         'years of relevant work)\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: CISSP',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 73,
              'cv_text': 'Cloud Security Engineer | Meridian Works (fictional) | 2014–2026 (12 years of '
                         'relevant work)\n'
                         'Responsibilities: Implemented aws organization-wide iam least privilege controls. '
                         'Led cloud incident containment and forensic investigation. Maintained cloud '
                         'monitoring dashboards. Automated security compliance evidence.\n'
                         'Professional development: CISSP\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 74,
              'cv_text': 'Career summary — Cloud Security Engineer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Cloud Security Engineer | Juniper Consulting (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: CISSP',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 75,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 4 years of relevant experience.\n'
                         'Selected assignments at Cypress Consulting (fictional) (2022–2026):\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: CISSP.',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 76,
              'cv_text': 'Career summary — Cloud Security Engineer\n'
                         'Bachelor’s degree in Information Systems\n'
                         'Cloud Security Engineer | Meridian Consulting (fictional) | 2014–2026 (12 years of '
                         'relevant work)\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Automated security compliance evidence.\n'
                         'Certification / training: CISSP',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 77,
              'cv_text': 'Cloud Infrastructure Engineer | Linden Group (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         'Responsibilities: Implemented aws organization-wide iam least privilege controls. '
                         'Escalated infrastructure alerts to the incident response team. Maintained '
                         'dashboards for service uptime and resource utilisation. Maintained weekly progress '
                         'records.\n'
                         'Professional development: CISSP\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 78,
              'cv_text': 'Cloud Infrastructure Engineer | Cobalt Group (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         'Responsibilities: Directed investigation and containment of compromised cloud '
                         'workloads. Rolled out and calibrated cloud-native detection rules for suspicious '
                         'activity. Redesigned identity permissions across AWS accounts to eliminate '
                         'excessive privileges. Maintained weekly progress records.\n'
                         'Professional development: CISSP\n'
                         'University qualification: Bachelor’s degree in Cybersecurity',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 79,
              'cv_text': 'Professional profile\n'
                         'Cloud Security Engineer with 7 years of relevant experience.\n'
                         'Selected assignments at Cobalt Works (fictional) (2019–2026):\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Cybersecurity.\n'
                         'Training: CISSP.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 80,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Information Systems\n'
                         'Cloud Infrastructure Engineer | Elm Consulting (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Maintained dashboards for service uptime and resource utilisation.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: AWS Solutions Architect Associate',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 81,
              'cv_text': 'Professional profile\n'
                         'Cloud Security Engineer with 9 years of relevant experience.\n'
                         'Selected assignments at Cobalt Services (fictional) (2017–2026):\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: CISSP.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 82,
              'cv_text': 'Qualifications: Bachelor’s degree in Cybersecurity; CISSP.\n'
                         'Career history: Cloud Infrastructure Engineer | Juniper Group (fictional) | '
                         '2017–2026 (9 years of relevant work).\n'
                         'Deployed and tuned cloud threat detection controls. Directed investigation and '
                         'containment of compromised cloud workloads. Implemented aws organization-wide iam '
                         'least privilege controls. Maintained weekly progress records.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 83,
              'cv_text': 'Cloud Security Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Security Engineer | Alder Consulting (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Maintained dashboards for service uptime and resource utilisation.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Automated security compliance evidence.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 84,
              'cv_text': 'Cloud Infrastructure Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Infrastructure Engineer | Alder Consulting (fictional) | 2023–2026 (3 years '
                         'of relevant work)\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Maintained cloud monitoring dashboards.\n'
                         '- Created cloud user roles from security-approved templates.\n'
                         '- Automated security compliance evidence.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 85,
              'cv_text': 'Career summary — Cloud Infrastructure Engineer\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'Cloud Infrastructure Engineer | Elm Works (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: CISSP',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 86,
              'cv_text': 'Cloud Infrastructure Engineer | Elm Services (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         'Responsibilities: Led cloud incident containment and forensic investigation. '
                         'Implemented aws organization-wide iam least privilege controls. Deployed and tuned '
                         'cloud threat detection controls. Automated security compliance evidence.\n'
                         'Professional development: CISSP\n'
                         'University qualification: Bachelor’s degree in Information Systems',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 87,
              'cv_text': 'Cloud Infrastructure Engineer | Juniper Group (fictional) | 2014–2026 (12 years of '
                         'relevant work)\n'
                         'Responsibilities: Maintained cloud monitoring dashboards. Led cloud incident '
                         'containment and forensic investigation. Provisioned aws iam roles using existing '
                         'policies. Prepared handover notes for colleagues.\n'
                         'Professional development: AWS Solutions Architect Associate\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 88,
              'cv_text': 'Qualifications: Bachelor’s degree in Cybersecurity; AWS Solutions Architect '
                         'Associate.\n'
                         'Career history: Cloud Infrastructure Engineer | Linden Group (fictional) | '
                         '2024–2026 (2 years of relevant work).\n'
                         'Deployed and tuned cloud threat detection controls. Led cloud incident containment '
                         'and forensic investigation. Provisioned aws iam roles using existing policies. '
                         'Automated security compliance evidence.',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 89,
              'cv_text': 'Cloud Security Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Security Engineer | Linden Group (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 90,
              'cv_text': 'Professional profile\n'
                         'Project Support Coordinator with 1 years of relevant experience.\n'
                         'Selected assignments at Juniper Works (fictional) (2025–2026):\n'
                         '- Escalated infrastructure alerts to the incident response team.\n'
                         '- Provisioned aws iam roles using existing policies.\n'
                         '- Maintained dashboards for service uptime and resource utilisation.\n'
                         '- Automated security compliance evidence.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: AWS Solutions Architect Associate.',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 91,
              'cv_text': 'Cloud Infrastructure Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Infrastructure Engineer | Juniper Technologies (fictional) | 2020–2026 (6 '
                         'years of relevant work)\n'
                         '- Escalated infrastructure alerts to the incident response team.\n'
                         '- Maintained dashboards for service uptime and resource utilisation.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'CREDENTIALS\n'
                         'AWS Solutions Architect Associate',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 92,
              'cv_text': 'Cloud Infrastructure Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Infrastructure Engineer | Meridian Technologies (fictional) | 2020–2026 (6 '
                         'years of relevant work)\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Automated security compliance evidence.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Information Systems\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 93,
              'cv_text': 'Cloud Security Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Security Engineer | Linden Works (fictional) | 2025–2026 (1 years of '
                         'relevant work)\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Deployed and tuned cloud threat detection controls.\n'
                         '- Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 94,
              'cv_text': 'Cloud Security Engineer | Alder Works (fictional) | 2017–2026 (9 years of relevant '
                         'work)\n'
                         'Responsibilities: Led cloud incident containment and forensic investigation. '
                         'Deployed and tuned cloud threat detection controls. Created cloud user roles from '
                         'security-approved templates. Automated security compliance evidence.\n'
                         'Professional development: CISSP\n'
                         'University qualification: Bachelor’s degree in Cybersecurity',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 95,
              'cv_text': 'Cloud Infrastructure Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Infrastructure Engineer | Cypress Works (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Monitored cloud availability alerts and escalated security events.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Automated security compliance evidence.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'CREDENTIALS\n'
                         'AWS Solutions Architect Associate',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 96,
              'cv_text': 'Qualifications: Bachelor’s degree in Information Systems; CISSP.\n'
                         'Career history: Cloud Security Engineer | Juniper Works (fictional) | 2017–2026 (9 '
                         'years of relevant work).\n'
                         'Deployed and tuned cloud threat detection controls. Implemented aws '
                         'organization-wide iam least privilege controls. Directed investigation and '
                         'containment of compromised cloud workloads. Maintained weekly progress records.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 97,
              'cv_text': 'Professional profile\n'
                         'Cloud Infrastructure Engineer with 5 years of relevant experience.\n'
                         'Selected assignments at Meridian Group (fictional) (2021–2026):\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Directed investigation and containment of compromised cloud workloads.\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Cybersecurity.\n'
                         'Training: CISSP.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 98,
              'cv_text': 'Cloud Infrastructure Engineer\n'
                         'WORK HISTORY\n'
                         'Cloud Infrastructure Engineer | Meridian Services (fictional) | 2016–2026 (10 '
                         'years of relevant work)\n'
                         '- Rolled out and calibrated cloud-native detection rules for suspicious activity.\n'
                         '- Led cloud incident containment and forensic investigation.\n'
                         '- Implemented aws organization-wide iam least privilege controls.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Cybersecurity\n'
                         'CREDENTIALS\n'
                         'CISSP',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 99,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; CISSP.\n'
                         'Career history: Cloud Security Engineer | Elm Consulting (fictional) | 2021–2026 '
                         '(5 years of relevant work).\n'
                         'Implemented aws organization-wide iam least privilege controls. Led cloud incident '
                         'containment and forensic investigation. Rolled out and calibrated cloud-native '
                         'detection rules for suspicious activity. Automated security compliance evidence.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 100,
              'cv_text': 'Qualifications: Bachelor’s degree in Cybersecurity; CISSP.\n'
                         'Career history: Cloud Infrastructure Engineer | Juniper Group (fictional) | '
                         '2018–2026 (8 years of relevant work).\n'
                         'Redesigned identity permissions across AWS accounts to eliminate excessive '
                         'privileges. Monitored cloud availability alerts and escalated security events. '
                         'Deployed and tuned cloud threat detection controls. Prepared handover notes for '
                         'colleagues.',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True}]},
 5: {'title': 'Clinical Data Manager',
     'job_description': 'Clinical Data Manager\n'
                        'Required: degree in Life Sciences or Health Informatics; 5+ years of relevant '
                        'experience; CDISC standards training. Demonstrated hands-on responsibility for: '
                        'owned clinical database lock and query reconciliation; mapped trial data to CDISC '
                        'SDTM standards; validated EDC edit checks and audit trails. Preferred: coordinated '
                        'regulatory submission data packages.',
     'cvs': [{'cv_id': 1,
              'cv_text': 'Clinical Research Coordinator | Alder Group (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         'Responsibilities: Owned clinical database lock and query reconciliation. Validated '
                         'edc edit checks and audit trails. Converted clinical study datasets into '
                         'SDTM-compliant domains. Maintained weekly progress records.\n'
                         'Professional development: CDISC standards training\n'
                         'University qualification: Bachelor’s degree in Health Informatics',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 2,
              'cv_text': 'Professional profile\n'
                         'Clinical Data Manager with 12 years of relevant experience.\n'
                         'Selected assignments at Elm Technologies (fictional) (2014–2026):\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Converted clinical study datasets into SDTM-compliant domains.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Health Informatics.\n'
                         'Training: CDISC standards training.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 3,
              'cv_text': 'Operations Assistant | Alder Services (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         'Responsibilities: Reviewed case report forms without sdtm mapping. Entered '
                         'clinical data and forwarded queries. Arranged monitoring visits and administered '
                         'study user accounts. Maintained weekly progress records.\n'
                         'Professional development: Good Clinical Practice training\n'
                         'University qualification: Bachelor’s degree in Business Administration',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 4,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Meridian Technologies (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Administration\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 5,
              'cv_text': 'Career summary — Clinical Research Coordinator\n'
                         'Bachelor’s degree in Life Sciences\n'
                         'Clinical Research Coordinator | Harbour Group (fictional) | 2014–2026 (12 years of '
                         'relevant work)\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Certification / training: CDISC standards training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 6,
              'cv_text': 'Career summary — Clinical Data Manager\n'
                         'Bachelor’s degree in Life Sciences\n'
                         'Clinical Data Manager | Meridian Group (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Certification / training: CDISC standards training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 7,
              'cv_text': 'Career summary — Project Support Coordinator\n'
                         'Bachelor’s degree in Business Administration\n'
                         'Project Support Coordinator | Juniper Works (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         '- Scheduled site visits and tracked edc access.\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Entered clinical data and forwarded queries.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: Good Clinical Practice training',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 8,
              'cv_text': 'Clinical Research Coordinator\n'
                         'WORK HISTORY\n'
                         'Clinical Research Coordinator | Cypress Services (fictional) | 2022–2026 (4 years '
                         'of relevant work)\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Scheduled site visits and tracked edc access.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Administration\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 9,
              'cv_text': 'Career summary — Clinical Research Coordinator\n'
                         'Bachelor’s degree in Life Sciences\n'
                         'Clinical Research Coordinator | Cypress Group (fictional) | 2020–2026 (6 years of '
                         'relevant work)\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Certification / training: CDISC standards training',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 10,
              'cv_text': 'Clinical Research Coordinator | Harbour Services (fictional) | 2022–2026 (4 years '
                         'of relevant work)\n'
                         'Responsibilities: Reconciled outstanding trial queries and authorised final '
                         'database freeze. Scheduled site visits and tracked edc access. Reviewed case '
                         'report forms without sdtm mapping. Maintained weekly progress records.\n'
                         'Professional development: CDISC standards training\n'
                         'University qualification: Bachelor’s degree in Business Administration',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 11,
              'cv_text': 'Clinical Research Coordinator\n'
                         'WORK HISTORY\n'
                         'Clinical Research Coordinator | Cobalt Group (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Administration\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 12,
              'cv_text': 'Qualifications: Bachelor’s degree in Health Informatics; CDISC standards '
                         'training.\n'
                         'Career history: Clinical Data Manager | Elm Consulting (fictional) | 2023–2026 (3 '
                         'years of relevant work).\n'
                         'Validated edc edit checks and audit trails. Reconciled outstanding trial queries '
                         'and authorised final database freeze. Converted clinical study datasets into '
                         'SDTM-compliant domains. Coordinated internal review meetings.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 13,
              'cv_text': 'Qualifications: Bachelor’s degree in Health Informatics; CDISC standards '
                         'training.\n'
                         'Career history: Clinical Research Coordinator | Linden Technologies (fictional) | '
                         '2021–2026 (5 years of relevant work).\n'
                         'Converted clinical study datasets into SDTM-compliant domains. Owned clinical '
                         'database lock and query reconciliation. Scheduled site visits and tracked edc '
                         'access. Maintained weekly progress records.',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 14,
              'cv_text': 'Clinical Research Coordinator\n'
                         'WORK HISTORY\n'
                         'Clinical Research Coordinator | Cypress Services (fictional) | 2022–2026 (4 years '
                         'of relevant work)\n'
                         '- Scheduled site visits and tracked edc access.\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Life Sciences\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 15,
              'cv_text': 'Clinical Research Coordinator\n'
                         'WORK HISTORY\n'
                         'Clinical Research Coordinator | Cobalt Consulting (fictional) | 2014–2026 (12 '
                         'years of relevant work)\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Administration\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 16,
              'cv_text': 'Career summary — Clinical Research Coordinator\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'Clinical Research Coordinator | Linden Services (fictional) | 2021–2026 (5 years '
                         'of relevant work)\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: CDISC standards training',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 17,
              'cv_text': 'Clinical Research Coordinator\n'
                         'WORK HISTORY\n'
                         'Clinical Research Coordinator | Cobalt Technologies (fictional) | 2017–2026 (9 '
                         'years of relevant work)\n'
                         '- Entered clinical data and forwarded queries.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 18,
              'cv_text': 'Project Support Coordinator | Elm Group (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         'Responsibilities: Arranged monitoring visits and administered study user accounts. '
                         'Entered clinical data and forwarded queries. Reviewed case report forms without '
                         'sdtm mapping. Maintained weekly progress records.\n'
                         'Professional development: Good Clinical Practice training\n'
                         'University qualification: Bachelor’s degree in Business Administration',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 19,
              'cv_text': 'Career summary — Operations Assistant\n'
                         'Bachelor’s degree in Business Administration\n'
                         'Operations Assistant | Alder Works (fictional) | 2019–2026 (7 years of relevant '
                         'work)\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Certification / training: Good Clinical Practice training',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 20,
              'cv_text': 'Career summary — Operations Assistant\n'
                         'Bachelor’s degree in Business Administration\n'
                         'Operations Assistant | Cypress Technologies (fictional) | 2024–2026 (2 years of '
                         'relevant work)\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Scheduled site visits and tracked edc access.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Good Clinical Practice training',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 21,
              'cv_text': 'Clinical Research Coordinator\n'
                         'WORK HISTORY\n'
                         'Clinical Research Coordinator | Elm Works (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Converted clinical study datasets into SDTM-compliant domains.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Life Sciences\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 22,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Juniper Group (fictional) | 2021–2026 (5 years of relevant '
                         'work)\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Converted clinical study datasets into SDTM-compliant domains.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Administration\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 23,
              'cv_text': 'Qualifications: Bachelor’s degree in Life Sciences; Good Clinical Practice '
                         'training.\n'
                         'Career history: Clinical Data Manager | Meridian Consulting (fictional) | '
                         '2015–2026 (11 years of relevant work).\n'
                         'Checked completeness of electronic case report forms. Scheduled site visits and '
                         'tracked edc access. Reconciled outstanding trial queries and authorised final '
                         'database freeze. Coordinated regulatory submission data packages.',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 24,
              'cv_text': 'Qualifications: Bachelor’s degree in Health Informatics; Good Clinical Practice '
                         'training.\n'
                         'Career history: Clinical Research Coordinator | Alder Works (fictional) | '
                         '2025–2026 (1 years of relevant work).\n'
                         'Arranged monitoring visits and administered study user accounts. Entered clinical '
                         'data and forwarded queries. Checked completeness of electronic case report forms. '
                         'Coordinated internal review meetings.',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 25,
              'cv_text': 'Clinical Data Manager | Juniper Group (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         'Responsibilities: Mapped trial data to cdisc sdtm standards. Owned clinical '
                         'database lock and query reconciliation. Validated edc edit checks and audit '
                         'trails. Coordinated internal review meetings.\n'
                         'Professional development: CDISC standards training\n'
                         'University qualification: Bachelor’s degree in Health Informatics',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 26,
              'cv_text': 'Project Support Coordinator\n'
                         'WORK HISTORY\n'
                         'Project Support Coordinator | Harbour Works (fictional) | 2014–2026 (12 years of '
                         'relevant work)\n'
                         '- Entered clinical data and forwarded queries.\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Administration\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 27,
              'cv_text': 'Career summary — Clinical Data Manager\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'Clinical Data Manager | Linden Group (fictional) | 2025–2026 (1 years of relevant '
                         'work)\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Converted clinical study datasets into SDTM-compliant domains.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Certification / training: CDISC standards training',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 28,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Alder Consulting (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 29,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Administration; Good Clinical '
                         'Practice training.\n'
                         'Career history: Operations Assistant | Cobalt Services (fictional) | 2021–2026 (5 '
                         'years of relevant work).\n'
                         'Entered study observations and routed discrepancies to data managers. Arranged '
                         'monitoring visits and administered study user accounts. Checked completeness of '
                         'electronic case report forms. Coordinated regulatory submission data packages.',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 30,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Administration; CDISC standards '
                         'training.\n'
                         'Career history: Clinical Research Coordinator | Harbour Technologies (fictional) | '
                         '2015–2026 (11 years of relevant work).\n'
                         'Mapped trial data to cdisc sdtm standards. Owned clinical database lock and query '
                         'reconciliation. Validated edc edit checks and audit trails. Prepared handover '
                         'notes for colleagues.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 31,
              'cv_text': 'Career summary — Clinical Data Manager\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'Clinical Data Manager | Meridian Consulting (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: CDISC standards training',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 32,
              'cv_text': 'Clinical Research Coordinator | Cypress Group (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         'Responsibilities: Owned clinical database lock and query reconciliation. Tested '
                         'electronic data capture validation rules and audit history. Converted clinical '
                         'study datasets into SDTM-compliant domains. Prepared handover notes for '
                         'colleagues.\n'
                         'Professional development: CDISC standards training\n'
                         'University qualification: Bachelor’s degree in Life Sciences',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 33,
              'cv_text': 'Operations Assistant\n'
                         'WORK HISTORY\n'
                         'Operations Assistant | Cobalt Services (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Entered clinical data and forwarded queries.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 34,
              'cv_text': 'Qualifications: Bachelor’s degree in Health Informatics; CDISC standards '
                         'training.\n'
                         'Career history: Clinical Data Manager | Linden Consulting (fictional) | 2015–2026 '
                         '(11 years of relevant work).\n'
                         'Mapped trial data to cdisc sdtm standards. Validated edc edit checks and audit '
                         'trails. Reconciled outstanding trial queries and authorised final database freeze. '
                         'Prepared handover notes for colleagues.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 35,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Linden Works (fictional) | 2015–2026 (11 years of relevant '
                         'work)\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Life Sciences\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 36,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Linden Services (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 37,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Administration; CDISC standards '
                         'training.\n'
                         'Career history: Clinical Data Manager | Meridian Technologies (fictional) | '
                         '2024–2026 (2 years of relevant work).\n'
                         'Owned clinical database lock and query reconciliation. Scheduled site visits and '
                         'tracked edc access. Reviewed case report forms without sdtm mapping. Coordinated '
                         'internal review meetings.',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 38,
              'cv_text': 'Clinical Research Coordinator\n'
                         'WORK HISTORY\n'
                         'Clinical Research Coordinator | Harbour Consulting (fictional) | 2015–2026 (11 '
                         'years of relevant work)\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 39,
              'cv_text': 'Career summary — Clinical Data Manager\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'Clinical Data Manager | Cobalt Works (fictional) | 2019–2026 (7 years of relevant '
                         'work)\n'
                         '- Entered clinical data and forwarded queries.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: Good Clinical Practice training',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 40,
              'cv_text': 'Qualifications: Bachelor’s degree in Health Informatics; Good Clinical Practice '
                         'training.\n'
                         'Career history: Clinical Research Coordinator | Juniper Group (fictional) | '
                         '2022–2026 (4 years of relevant work).\n'
                         'Checked completeness of electronic case report forms. Entered clinical data and '
                         'forwarded queries. Scheduled site visits and tracked edc access. Maintained weekly '
                         'progress records.',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 41,
              'cv_text': 'Clinical Data Manager | Linden Technologies (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         'Responsibilities: Converted clinical study datasets into SDTM-compliant domains. '
                         'Entered clinical data and forwarded queries. Validated edc edit checks and audit '
                         'trails. Prepared handover notes for colleagues.\n'
                         'Professional development: CDISC standards training\n'
                         'University qualification: Bachelor’s degree in Life Sciences',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 42,
              'cv_text': 'Clinical Data Manager | Alder Works (fictional) | 2014–2026 (12 years of relevant '
                         'work)\n'
                         'Responsibilities: Mapped trial data to cdisc sdtm standards. Reconciled '
                         'outstanding trial queries and authorised final database freeze. Scheduled site '
                         'visits and tracked edc access. Coordinated regulatory submission data packages.\n'
                         'Professional development: CDISC standards training\n'
                         'University qualification: Bachelor’s degree in Health Informatics',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 43,
              'cv_text': 'Career summary — Clinical Research Coordinator\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'Clinical Research Coordinator | Cypress Works (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: CDISC standards training',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 44,
              'cv_text': 'Qualifications: Bachelor’s degree in Health Informatics; Good Clinical Practice '
                         'training.\n'
                         'Career history: Clinical Research Coordinator | Harbour Group (fictional) | '
                         '2025–2026 (1 years of relevant work).\n'
                         'Converted clinical study datasets into SDTM-compliant domains. Reconciled '
                         'outstanding trial queries and authorised final database freeze. Arranged '
                         'monitoring visits and administered study user accounts. Coordinated regulatory '
                         'submission data packages.',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 45,
              'cv_text': 'Operations Assistant\n'
                         'WORK HISTORY\n'
                         'Operations Assistant | Cobalt Services (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 46,
              'cv_text': 'Project Support Coordinator | Harbour Technologies (fictional) | 2019–2026 (7 '
                         'years of relevant work)\n'
                         'Responsibilities: Reviewed case report forms without sdtm mapping. Entered study '
                         'observations and routed discrepancies to data managers. Scheduled site visits and '
                         'tracked edc access. Coordinated regulatory submission data packages.\n'
                         'Professional development: Good Clinical Practice training\n'
                         'University qualification: Bachelor’s degree in Business Administration',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 47,
              'cv_text': 'Professional profile\n'
                         'Clinical Research Coordinator with 1 years of relevant experience.\n'
                         'Selected assignments at Cobalt Services (fictional) (2025–2026):\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Life Sciences.\n'
                         'Training: Good Clinical Practice training.',
              'macro_score': 4.0,
              'micro_score': 4.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 48,
              'cv_text': 'Professional profile\n'
                         'Clinical Research Coordinator with 1 years of relevant experience.\n'
                         'Selected assignments at Linden Consulting (fictional) (2025–2026):\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Entered clinical data and forwarded queries.\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Academic background: Bachelor’s degree in Business Administration.\n'
                         'Training: Good Clinical Practice training.',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 49,
              'cv_text': 'Career summary — Clinical Data Manager\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'Clinical Data Manager | Alder Consulting (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Certification / training: Good Clinical Practice training',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 50,
              'cv_text': 'Career summary — Clinical Data Manager\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'Clinical Data Manager | Juniper Services (fictional) | 2025–2026 (1 years of '
                         'relevant work)\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: CDISC standards training',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 51,
              'cv_text': 'Clinical Data Manager | Cypress Services (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         'Responsibilities: Owned clinical database lock and query reconciliation. Tested '
                         'electronic data capture validation rules and audit history. Converted clinical '
                         'study datasets into SDTM-compliant domains. Maintained weekly progress records.\n'
                         'Professional development: CDISC standards training\n'
                         'University qualification: Bachelor’s degree in Health Informatics',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 52,
              'cv_text': 'Career summary — Clinical Data Manager\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'Clinical Data Manager | Meridian Works (fictional) | 2020–2026 (6 years of '
                         'relevant work)\n'
                         '- Converted clinical study datasets into SDTM-compliant domains.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Certification / training: CDISC standards training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 53,
              'cv_text': 'Career summary — Clinical Research Coordinator\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'Clinical Research Coordinator | Elm Technologies (fictional) | 2023–2026 (3 years '
                         'of relevant work)\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Scheduled site visits and tracked edc access.\n'
                         '- Entered clinical data and forwarded queries.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Good Clinical Practice training',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 54,
              'cv_text': 'Clinical Research Coordinator\n'
                         'WORK HISTORY\n'
                         'Clinical Research Coordinator | Alder Services (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Life Sciences\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 55,
              'cv_text': 'Qualifications: Bachelor’s degree in Life Sciences; Good Clinical Practice '
                         'training.\n'
                         'Career history: Clinical Data Manager | Alder Group (fictional) | 2015–2026 (11 '
                         'years of relevant work).\n'
                         'Validated edc edit checks and audit trails. Converted clinical study datasets into '
                         'SDTM-compliant domains. Owned clinical database lock and query reconciliation. '
                         'Prepared handover notes for colleagues.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 56,
              'cv_text': 'Qualifications: Bachelor’s degree in Health Informatics; CDISC standards '
                         'training.\n'
                         'Career history: Clinical Research Coordinator | Meridian Technologies (fictional) '
                         '| 2018–2026 (8 years of relevant work).\n'
                         'Validated edc edit checks and audit trails. Reconciled outstanding trial queries '
                         'and authorised final database freeze. Converted clinical study datasets into '
                         'SDTM-compliant domains. Coordinated regulatory submission data packages.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 57,
              'cv_text': 'Career summary — Clinical Data Manager\n'
                         'Bachelor’s degree in Business Administration\n'
                         'Clinical Data Manager | Meridian Consulting (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Scheduled site visits and tracked edc access.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Good Clinical Practice training',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 58,
              'cv_text': 'Project Support Coordinator\n'
                         'WORK HISTORY\n'
                         'Project Support Coordinator | Linden Services (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Administration\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 59,
              'cv_text': 'Career summary — Clinical Data Manager\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'Clinical Data Manager | Harbour Services (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Certification / training: Good Clinical Practice training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 60,
              'cv_text': 'Professional profile\n'
                         'Clinical Research Coordinator with 3 years of relevant experience.\n'
                         'Selected assignments at Meridian Consulting (fictional) (2023–2026):\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Life Sciences.\n'
                         'Training: CDISC standards training.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 61,
              'cv_text': 'Professional profile\n'
                         'Clinical Data Manager with 11 years of relevant experience.\n'
                         'Selected assignments at Cobalt Services (fictional) (2015–2026):\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Business Administration.\n'
                         'Training: Good Clinical Practice training.',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 62,
              'cv_text': 'Professional profile\n'
                         'Clinical Data Manager with 10 years of relevant experience.\n'
                         'Selected assignments at Cobalt Consulting (fictional) (2016–2026):\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Converted clinical study datasets into SDTM-compliant domains.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Business Administration.\n'
                         'Training: Good Clinical Practice training.',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 63,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Elm Technologies (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Administration\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 64,
              'cv_text': 'Career summary — Clinical Research Coordinator\n'
                         'Bachelor’s degree in Business Administration\n'
                         'Clinical Research Coordinator | Harbour Group (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Entered clinical data and forwarded queries.\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Certification / training: Good Clinical Practice training',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 65,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Elm Services (fictional) | 2014–2026 (12 years of relevant '
                         'work)\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 66,
              'cv_text': 'Professional profile\n'
                         'Clinical Data Manager with 2 years of relevant experience.\n'
                         'Selected assignments at Alder Works (fictional) (2024–2026):\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Academic background: Bachelor’s degree in Business Administration.\n'
                         'Training: CDISC standards training.',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 67,
              'cv_text': 'Professional profile\n'
                         'Clinical Research Coordinator with 6 years of relevant experience.\n'
                         'Selected assignments at Meridian Consulting (fictional) (2020–2026):\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Academic background: Bachelor’s degree in Business Administration.\n'
                         'Training: CDISC standards training.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 68,
              'cv_text': 'Professional profile\n'
                         'Clinical Data Manager with 11 years of relevant experience.\n'
                         'Selected assignments at Alder Technologies (fictional) (2015–2026):\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Converted clinical study datasets into SDTM-compliant domains.\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Health Informatics.\n'
                         'Training: CDISC standards training.',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 69,
              'cv_text': 'Clinical Research Coordinator | Meridian Group (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         'Responsibilities: Owned clinical database lock and query reconciliation. Reviewed '
                         'case report forms without sdtm mapping. Validated edc edit checks and audit '
                         'trails. Maintained weekly progress records.\n'
                         'Professional development: CDISC standards training\n'
                         'University qualification: Bachelor’s degree in Health Informatics',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 70,
              'cv_text': 'Clinical Research Coordinator\n'
                         'WORK HISTORY\n'
                         'Clinical Research Coordinator | Cobalt Works (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Converted clinical study datasets into SDTM-compliant domains.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Administration\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 71,
              'cv_text': 'Qualifications: Bachelor’s degree in Life Sciences; CDISC standards training.\n'
                         'Career history: Clinical Research Coordinator | Cobalt Consulting (fictional) | '
                         '2017–2026 (9 years of relevant work).\n'
                         'Tested electronic data capture validation rules and audit history. Reconciled '
                         'outstanding trial queries and authorised final database freeze. Mapped trial data '
                         'to cdisc sdtm standards. Coordinated internal review meetings.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 72,
              'cv_text': 'Clinical Research Coordinator | Meridian Services (fictional) | 2023–2026 (3 years '
                         'of relevant work)\n'
                         'Responsibilities: Entered study observations and routed discrepancies to data '
                         'managers. Scheduled site visits and tracked edc access. Checked completeness of '
                         'electronic case report forms. Maintained weekly progress records.\n'
                         'Professional development: Good Clinical Practice training\n'
                         'University qualification: Bachelor’s degree in Business Administration',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 73,
              'cv_text': 'Career summary — Clinical Research Coordinator\n'
                         'Bachelor’s degree in Business Administration\n'
                         'Clinical Research Coordinator | Harbour Works (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Certification / training: Good Clinical Practice training',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 74,
              'cv_text': 'Operations Assistant | Elm Group (fictional) | 2014–2026 (12 years of relevant '
                         'work)\n'
                         'Responsibilities: Reviewed case report forms without sdtm mapping. Scheduled site '
                         'visits and tracked edc access. Entered clinical data and forwarded queries. '
                         'Coordinated regulatory submission data packages.\n'
                         'Professional development: Good Clinical Practice training\n'
                         'University qualification: Bachelor’s degree in Business Administration',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 75,
              'cv_text': 'Clinical Data Manager | Cobalt Consulting (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         'Responsibilities: Tested electronic data capture validation rules and audit '
                         'history. Mapped trial data to cdisc sdtm standards. Reconciled outstanding trial '
                         'queries and authorised final database freeze. Maintained weekly progress records.\n'
                         'Professional development: CDISC standards training\n'
                         'University qualification: Bachelor’s degree in Life Sciences',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 76,
              'cv_text': 'Professional profile\n'
                         'Clinical Data Manager with 10 years of relevant experience.\n'
                         'Selected assignments at Cypress Group (fictional) (2016–2026):\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Converted clinical study datasets into SDTM-compliant domains.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Academic background: Bachelor’s degree in Life Sciences.\n'
                         'Training: CDISC standards training.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 77,
              'cv_text': 'Qualifications: Bachelor’s degree in Life Sciences; CDISC standards training.\n'
                         'Career history: Clinical Data Manager | Meridian Group (fictional) | 2021–2026 (5 '
                         'years of relevant work).\n'
                         'Converted clinical study datasets into SDTM-compliant domains. Validated edc edit '
                         'checks and audit trails. Entered study observations and routed discrepancies to '
                         'data managers. Coordinated regulatory submission data packages.',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 78,
              'cv_text': 'Professional profile\n'
                         'Clinical Data Manager with 1 years of relevant experience.\n'
                         'Selected assignments at Cypress Services (fictional) (2025–2026):\n'
                         '- Scheduled site visits and tracked edc access.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Life Sciences.\n'
                         'Training: CDISC standards training.',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 79,
              'cv_text': 'Professional profile\n'
                         'Project Support Coordinator with 9 years of relevant experience.\n'
                         'Selected assignments at Juniper Services (fictional) (2017–2026):\n'
                         '- Entered clinical data and forwarded queries.\n'
                         '- Scheduled site visits and tracked edc access.\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Business Administration.\n'
                         'Training: Good Clinical Practice training.',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 80,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Cobalt Consulting (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Life Sciences\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 81,
              'cv_text': 'Qualifications: Bachelor’s degree in Life Sciences; Good Clinical Practice '
                         'training.\n'
                         'Career history: Clinical Research Coordinator | Juniper Works (fictional) | '
                         '2021–2026 (5 years of relevant work).\n'
                         'Converted clinical study datasets into SDTM-compliant domains. Arranged monitoring '
                         'visits and administered study user accounts. Entered study observations and routed '
                         'discrepancies to data managers. Coordinated internal review meetings.',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 82,
              'cv_text': 'Professional profile\n'
                         'Clinical Research Coordinator with 6 years of relevant experience.\n'
                         'Selected assignments at Alder Consulting (fictional) (2020–2026):\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Academic background: Bachelor’s degree in Health Informatics.\n'
                         'Training: Good Clinical Practice training.',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 83,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Administration; CDISC standards '
                         'training.\n'
                         'Career history: Clinical Research Coordinator | Linden Technologies (fictional) | '
                         '2021–2026 (5 years of relevant work).\n'
                         'Validated edc edit checks and audit trails. Reconciled outstanding trial queries '
                         'and authorised final database freeze. Converted clinical study datasets into '
                         'SDTM-compliant domains. Coordinated regulatory submission data packages.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 84,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Elm Works (fictional) | 2018–2026 (8 years of relevant '
                         'work)\n'
                         '- Entered clinical data and forwarded queries.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Life Sciences\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 85,
              'cv_text': 'Qualifications: Bachelor’s degree in Health Informatics; CDISC standards '
                         'training.\n'
                         'Career history: Clinical Data Manager | Harbour Group (fictional) | 2018–2026 (8 '
                         'years of relevant work).\n'
                         'Owned clinical database lock and query reconciliation. Mapped trial data to cdisc '
                         'sdtm standards. Arranged monitoring visits and administered study user accounts. '
                         'Coordinated regulatory submission data packages.',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 86,
              'cv_text': 'Professional profile\n'
                         'Clinical Research Coordinator with 8 years of relevant experience.\n'
                         'Selected assignments at Cobalt Services (fictional) (2018–2026):\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Business Administration.\n'
                         'Training: Good Clinical Practice training.',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 87,
              'cv_text': 'Project Support Coordinator | Juniper Consulting (fictional) | 2025–2026 (1 years '
                         'of relevant work)\n'
                         'Responsibilities: Reviewed case report forms without sdtm mapping. Entered study '
                         'observations and routed discrepancies to data managers. Arranged monitoring visits '
                         'and administered study user accounts. Coordinated regulatory submission data '
                         'packages.\n'
                         'Professional development: Good Clinical Practice training\n'
                         'University qualification: Bachelor’s degree in Life Sciences',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 88,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Cobalt Technologies (fictional) | 2020–2026 (6 years of '
                         'relevant work)\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Life Sciences\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 89,
              'cv_text': 'Clinical Research Coordinator\n'
                         'WORK HISTORY\n'
                         'Clinical Research Coordinator | Juniper Consulting (fictional) | 2018–2026 (8 '
                         'years of relevant work)\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Tested electronic data capture validation rules and audit history.\n'
                         '- Converted clinical study datasets into SDTM-compliant domains.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 90,
              'cv_text': 'Career summary — Project Support Coordinator\n'
                         'Bachelor’s degree in Life Sciences\n'
                         'Project Support Coordinator | Cypress Consulting (fictional) | 2023–2026 (3 years '
                         'of relevant work)\n'
                         '- Scheduled site visits and tracked edc access.\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Entered clinical data and forwarded queries.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: Good Clinical Practice training',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 91,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Administration; Good Clinical '
                         'Practice training.\n'
                         'Career history: Clinical Research Coordinator | Juniper Technologies (fictional) | '
                         '2017–2026 (9 years of relevant work).\n'
                         'Reconciled outstanding trial queries and authorised final database freeze. Tested '
                         'electronic data capture validation rules and audit history. Reviewed case report '
                         'forms without sdtm mapping. Coordinated regulatory submission data packages.',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 92,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Administration; Good Clinical '
                         'Practice training.\n'
                         'Career history: Clinical Research Coordinator | Cypress Services (fictional) | '
                         '2019–2026 (7 years of relevant work).\n'
                         'Arranged monitoring visits and administered study user accounts. Entered study '
                         'observations and routed discrepancies to data managers. Reviewed case report forms '
                         'without sdtm mapping. Maintained weekly progress records.',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 93,
              'cv_text': 'Professional profile\n'
                         'Clinical Data Manager with 11 years of relevant experience.\n'
                         'Selected assignments at Alder Consulting (fictional) (2015–2026):\n'
                         '- Validated edc edit checks and audit trails.\n'
                         '- Entered study observations and routed discrepancies to data managers.\n'
                         '- Mapped trial data to cdisc sdtm standards.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Academic background: Bachelor’s degree in Business Administration.\n'
                         'Training: Good Clinical Practice training.',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 94,
              'cv_text': 'Clinical Research Coordinator | Harbour Consulting (fictional) | 2023–2026 (3 '
                         'years of relevant work)\n'
                         'Responsibilities: Validated edc edit checks and audit trails. Reviewed case report '
                         'forms without sdtm mapping. Entered study observations and routed discrepancies to '
                         'data managers. Coordinated regulatory submission data packages.\n'
                         'Professional development: CDISC standards training\n'
                         'University qualification: Bachelor’s degree in Business Administration',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 95,
              'cv_text': 'Qualifications: Bachelor’s degree in Health Informatics; CDISC standards '
                         'training.\n'
                         'Career history: Clinical Data Manager | Harbour Consulting (fictional) | 2016–2026 '
                         '(10 years of relevant work).\n'
                         'Converted clinical study datasets into SDTM-compliant domains. Tested electronic '
                         'data capture validation rules and audit history. Owned clinical database lock and '
                         'query reconciliation. Coordinated regulatory submission data packages.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 96,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Elm Works (fictional) | 2025–2026 (1 years of relevant '
                         'work)\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Checked completeness of electronic case report forms.\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Administration\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 97,
              'cv_text': 'Professional profile\n'
                         'Clinical Research Coordinator with 9 years of relevant experience.\n'
                         'Selected assignments at Harbour Consulting (fictional) (2017–2026):\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Scheduled site visits and tracked edc access.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'Academic background: Bachelor’s degree in Health Informatics.\n'
                         'Training: Good Clinical Practice training.',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 98,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Meridian Group (fictional) | 2024–2026 (2 years of '
                         'relevant work)\n'
                         '- Owned clinical database lock and query reconciliation.\n'
                         '- Scheduled site visits and tracked edc access.\n'
                         '- Reviewed case report forms without sdtm mapping.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Health Informatics\n'
                         'CREDENTIALS\n'
                         'CDISC standards training',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 99,
              'cv_text': 'Qualifications: Bachelor’s degree in Health Informatics; CDISC standards '
                         'training.\n'
                         'Career history: Clinical Research Coordinator | Cypress Services (fictional) | '
                         '2022–2026 (4 years of relevant work).\n'
                         'Tested electronic data capture validation rules and audit history. Entered '
                         'clinical data and forwarded queries. Checked completeness of electronic case '
                         'report forms. Coordinated internal review meetings.',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 100,
              'cv_text': 'Clinical Data Manager\n'
                         'WORK HISTORY\n'
                         'Clinical Data Manager | Alder Group (fictional) | 2019–2026 (7 years of relevant '
                         'work)\n'
                         '- Arranged monitoring visits and administered study user accounts.\n'
                         '- Converted clinical study datasets into SDTM-compliant domains.\n'
                         '- Reconciled outstanding trial queries and authorised final database freeze.\n'
                         '- Coordinated regulatory submission data packages.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Administration\n'
                         'CREDENTIALS\n'
                         'Good Clinical Practice training',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False}]},
 6: {'title': 'Senior Data Engineer',
     'job_description': 'Senior Data Engineer\n'
                        'Required: degree in Computer Science or Engineering; 5+ years of relevant '
                        'experience; Databricks Data Engineer Professional. Demonstrated hands-on '
                        'responsibility for: built production Spark pipelines with incremental recovery; '
                        'implemented CDC ingestion with schema evolution; owned Airflow orchestration and '
                        'production incident recovery. Preferred: implemented automated data quality '
                        'contracts.',
     'cvs': [{'cv_id': 1,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 4 years of relevant experience.\n'
                         'Selected assignments at Linden Consulting (fictional) (2022–2026):\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 2,
              'cv_text': 'Qualifications: Bachelor’s degree in Engineering; Power BI Data Analyst '
                         'Associate.\n'
                         'Career history: Business Intelligence Developer | Juniper Technologies (fictional) '
                         '| 2023–2026 (3 years of relevant work).\n'
                         'Scheduled full-refresh batch exports. Maintained Airflow workflows and restored '
                         'failed production data jobs. Built production spark pipelines with incremental '
                         'recovery. Implemented automated data quality contracts.',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 3,
              'cv_text': 'Career summary — Senior Data Engineer\n'
                         'Bachelor’s degree in Engineering\n'
                         'Senior Data Engineer | Cypress Services (fictional) | 2024–2026 (2 years of '
                         'relevant work)\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 4,
              'cv_text': 'Professional profile\n'
                         'Senior Data Engineer with 3 years of relevant experience.\n'
                         'Selected assignments at Juniper Consulting (fictional) (2023–2026):\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Business Analytics.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 5,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Linden Services (fictional) | 2016–2026 (10 '
                         'years of relevant work)\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Power BI Data Analyst Associate',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 6,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Business Intelligence Developer | Cypress Works (fictional) | 2016–2026 (10 years '
                         'of relevant work)\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 7,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Business Intelligence Developer | Alder Group (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 8,
              'cv_text': 'Professional profile\n'
                         'Project Support Coordinator with 4 years of relevant experience.\n'
                         'Selected assignments at Cypress Technologies (fictional) (2022–2026):\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Built sql reporting extracts for dashboards.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Academic background: Bachelor’s degree in Business Analytics.\n'
                         'Training: Power BI Data Analyst Associate.',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 9,
              'cv_text': 'Senior Data Engineer | Cobalt Works (fictional) | 2014–2026 (12 years of relevant '
                         'work)\n'
                         'Responsibilities: Developed fault-tolerant incremental processing jobs using '
                         'Apache Spark. Built change-data-capture feeds that handled evolving source '
                         'schemas. Watched reporting schedules and opened support tickets. Maintained weekly '
                         'progress records.\n'
                         'Professional development: Databricks Data Engineer Professional\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 10,
              'cv_text': 'Senior Data Engineer\n'
                         'WORK HISTORY\n'
                         'Senior Data Engineer | Linden Technologies (fictional) | 2015–2026 (11 years of '
                         'relevant work)\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Scheduled full-refresh batch exports.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Power BI Data Analyst Associate',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 11,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 2 years of relevant experience.\n'
                         'Selected assignments at Juniper Consulting (fictional) (2024–2026):\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 12,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 8 years of relevant experience.\n'
                         'Selected assignments at Juniper Consulting (fictional) (2018–2026):\n'
                         '- Scheduled full-refresh batch exports.\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Academic background: Bachelor’s degree in Business Analytics.\n'
                         'Training: Power BI Data Analyst Associate.',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 13,
              'cv_text': 'Senior Data Engineer | Elm Group (fictional) | 2021–2026 (5 years of relevant '
                         'work)\n'
                         'Responsibilities: Implemented cdc ingestion with schema evolution. Built '
                         'production spark pipelines with incremental recovery. Maintained Airflow workflows '
                         'and restored failed production data jobs. Coordinated internal review meetings.\n'
                         'Professional development: Databricks Data Engineer Professional\n'
                         'University qualification: Bachelor’s degree in Engineering',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 14,
              'cv_text': 'Senior Data Engineer | Meridian Services (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         'Responsibilities: Built sql reporting extracts for dashboards. Built '
                         'change-data-capture feeds that handled evolving source schemas. Monitored '
                         'scheduled reports and escalated pipeline failures. Implemented automated data '
                         'quality contracts.\n'
                         'Professional development: Databricks Data Engineer Professional\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 15,
              'cv_text': 'Project Support Coordinator | Elm Works (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         'Responsibilities: Wrote SQL extracts for management reporting. Monitored scheduled '
                         'reports and escalated pipeline failures. Scheduled full-refresh batch exports. '
                         'Implemented automated data quality contracts.\n'
                         'Professional development: Power BI Data Analyst Associate\n'
                         'University qualification: Bachelor’s degree in Business Analytics',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 16,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 4 years of relevant experience.\n'
                         'Selected assignments at Juniper Works (fictional) (2022–2026):\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Academic background: Bachelor’s degree in Business Analytics.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 17,
              'cv_text': 'Qualifications: Bachelor’s degree in Engineering; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Senior Data Engineer | Harbour Works (fictional) | 2015–2026 (11 '
                         'years of relevant work).\n'
                         'Built production spark pipelines with incremental recovery. Owned airflow '
                         'orchestration and production incident recovery. Implemented cdc ingestion with '
                         'schema evolution. Implemented automated data quality contracts.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 18,
              'cv_text': 'Business Intelligence Developer | Linden Services (fictional) | 2020–2026 (6 years '
                         'of relevant work)\n'
                         'Responsibilities: Built production spark pipelines with incremental recovery. '
                         'Maintained Airflow workflows and restored failed production data jobs. Built '
                         'change-data-capture feeds that handled evolving source schemas. Implemented '
                         'automated data quality contracts.\n'
                         'Professional development: Databricks Data Engineer Professional\n'
                         'University qualification: Bachelor’s degree in Engineering',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 19,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Business Intelligence Developer | Meridian Technologies (fictional) | 2023–2026 (3 '
                         'years of relevant work)\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 20,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'Business Intelligence Developer | Cypress Group (fictional) | 2022–2026 (4 years '
                         'of relevant work)\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 21,
              'cv_text': 'Career summary — Project Support Coordinator\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'Project Support Coordinator | Meridian Works (fictional) | 2020–2026 (6 years of '
                         'relevant work)\n'
                         '- Built sql reporting extracts for dashboards.\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: Power BI Data Analyst Associate',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 22,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Senior Data Engineer | Meridian Works (fictional) | 2025–2026 (1 '
                         'years of relevant work).\n'
                         'Built production spark pipelines with incremental recovery. Implemented cdc '
                         'ingestion with schema evolution. Owned airflow orchestration and production '
                         'incident recovery. Prepared handover notes for colleagues.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 23,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Analytics; Power BI Data Analyst '
                         'Associate.\n'
                         'Career history: Operations Assistant | Elm Consulting (fictional) | 2015–2026 (11 '
                         'years of relevant work).\n'
                         'Scheduled full-refresh batch exports. Monitored scheduled reports and escalated '
                         'pipeline failures. Wrote SQL extracts for management reporting. Implemented '
                         'automated data quality contracts.',
              'macro_score': 3.0,
              'micro_score': 1.0,
              'total_score': 4.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 24,
              'cv_text': 'Career summary — Project Support Coordinator\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'Project Support Coordinator | Harbour Group (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Scheduled full-refresh batch exports.\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Certification / training: Power BI Data Analyst Associate',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 25,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 7 years of relevant experience.\n'
                         'Selected assignments at Cobalt Works (fictional) (2019–2026):\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Academic background: Bachelor’s degree in Engineering.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 26,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Analytics; Power BI Data Analyst '
                         'Associate.\n'
                         'Career history: Senior Data Engineer | Cobalt Group (fictional) | 2015–2026 (11 '
                         'years of relevant work).\n'
                         'Owned airflow orchestration and production incident recovery. Scheduled '
                         'full-refresh batch exports. Built production spark pipelines with incremental '
                         'recovery. Maintained weekly progress records.',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 27,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Meridian Services (fictional) | 2023–2026 (3 '
                         'years of relevant work)\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Implemented automated data quality contracts.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 28,
              'cv_text': 'Senior Data Engineer\n'
                         'WORK HISTORY\n'
                         'Senior Data Engineer | Elm Works (fictional) | 2019–2026 (7 years of relevant '
                         'work)\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Implemented automated data quality contracts.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'CREDENTIALS\n'
                         'Power BI Data Analyst Associate',
              'macro_score': 5.0,
              'micro_score': 5.0,
              'total_score': 10.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 29,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Linden Works (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Implemented automated data quality contracts.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Engineering\n'
                         'CREDENTIALS\n'
                         'Power BI Data Analyst Associate',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 30,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Juniper Works (fictional) | 2017–2026 (9 years '
                         'of relevant work)\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Engineering\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 31,
              'cv_text': 'Professional profile\n'
                         'Senior Data Engineer with 8 years of relevant experience.\n'
                         'Selected assignments at Cobalt Works (fictional) (2018–2026):\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Engineering.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 32,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 5 years of relevant experience.\n'
                         'Selected assignments at Elm Works (fictional) (2021–2026):\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 33,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Cypress Group (fictional) | 2023–2026 (3 years '
                         'of relevant work)\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 34,
              'cv_text': 'Business Intelligence Developer | Elm Technologies (fictional) | 2025–2026 (1 '
                         'years of relevant work)\n'
                         'Responsibilities: Scheduled full-refresh batch exports. Watched reporting '
                         'schedules and opened support tickets. Built sql reporting extracts for dashboards. '
                         'Implemented automated data quality contracts.\n'
                         'Professional development: Power BI Data Analyst Associate\n'
                         'University qualification: Bachelor’s degree in Business Analytics',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 35,
              'cv_text': 'Business Intelligence Developer | Cobalt Technologies (fictional) | 2015–2026 (11 '
                         'years of relevant work)\n'
                         'Responsibilities: Implemented cdc ingestion with schema evolution. Maintained '
                         'Airflow workflows and restored failed production data jobs. Developed '
                         'fault-tolerant incremental processing jobs using Apache Spark. Implemented '
                         'automated data quality contracts.\n'
                         'Professional development: Databricks Data Engineer Professional\n'
                         'University qualification: Bachelor’s degree in Business Analytics',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 36,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Meridian Group (fictional) | 2020–2026 (6 years '
                         'of relevant work)\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Implemented automated data quality contracts.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Engineering\n'
                         'CREDENTIALS\n'
                         'Power BI Data Analyst Associate',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 37,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Engineering\n'
                         'Business Intelligence Developer | Cypress Technologies (fictional) | 2021–2026 (5 '
                         'years of relevant work)\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Built sql reporting extracts for dashboards.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 38,
              'cv_text': 'Career summary — Operations Assistant\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'Operations Assistant | Linden Services (fictional) | 2017–2026 (9 years of '
                         'relevant work)\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: Power BI Data Analyst Associate',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 39,
              'cv_text': 'Senior Data Engineer\n'
                         'WORK HISTORY\n'
                         'Senior Data Engineer | Meridian Services (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 40,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Elm Technologies (fictional) | 2020–2026 (6 '
                         'years of relevant work)\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Implemented automated data quality contracts.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Power BI Data Analyst Associate',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 41,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 1 years of relevant experience.\n'
                         'Selected assignments at Juniper Technologies (fictional) (2025–2026):\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Academic background: Bachelor’s degree in Business Analytics.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 42,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'Business Intelligence Developer | Linden Group (fictional) | 2024–2026 (2 years of '
                         'relevant work)\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Scheduled full-refresh batch exports.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 43,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 3 years of relevant experience.\n'
                         'Selected assignments at Linden Services (fictional) (2023–2026):\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Business Analytics.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 44,
              'cv_text': 'Professional profile\n'
                         'Operations Assistant with 5 years of relevant experience.\n'
                         'Selected assignments at Alder Consulting (fictional) (2021–2026):\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Scheduled full-refresh batch exports.\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Business Analytics.\n'
                         'Training: Power BI Data Analyst Associate.',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 45,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Harbour Services (fictional) | 2018–2026 (8 '
                         'years of relevant work)\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Implemented automated data quality contracts.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 46,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Engineering\n'
                         'Business Intelligence Developer | Juniper Services (fictional) | 2014–2026 (12 '
                         'years of relevant work)\n'
                         '- Scheduled full-refresh batch exports.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 47,
              'cv_text': 'Qualifications: Bachelor’s degree in Engineering; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Senior Data Engineer | Cypress Works (fictional) | 2018–2026 (8 '
                         'years of relevant work).\n'
                         'Owned airflow orchestration and production incident recovery. Built '
                         'change-data-capture feeds that handled evolving source schemas. Built production '
                         'spark pipelines with incremental recovery. Implemented automated data quality '
                         'contracts.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 48,
              'cv_text': 'Senior Data Engineer | Elm Services (fictional) | 2019–2026 (7 years of relevant '
                         'work)\n'
                         'Responsibilities: Scheduled full-refresh batch exports. Maintained Airflow '
                         'workflows and restored failed production data jobs. Wrote SQL extracts for '
                         'management reporting. Maintained weekly progress records.\n'
                         'Professional development: Power BI Data Analyst Associate\n'
                         'University qualification: Bachelor’s degree in Engineering',
              'macro_score': 6.0,
              'micro_score': 2.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 49,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Engineering\n'
                         'Business Intelligence Developer | Juniper Services (fictional) | 2018–2026 (8 '
                         'years of relevant work)\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: Power BI Data Analyst Associate',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 50,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Elm Services (fictional) | 2019–2026 (7 years of '
                         'relevant work)\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Implemented automated data quality contracts.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 51,
              'cv_text': 'Professional profile\n'
                         'Senior Data Engineer with 4 years of relevant experience.\n'
                         'Selected assignments at Elm Services (fictional) (2022–2026):\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 52,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'Business Intelligence Developer | Elm Technologies (fictional) | 2021–2026 (5 '
                         'years of relevant work)\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Power BI Data Analyst Associate',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 53,
              'cv_text': 'Qualifications: Bachelor’s degree in Engineering; Power BI Data Analyst '
                         'Associate.\n'
                         'Career history: Senior Data Engineer | Elm Consulting (fictional) | 2014–2026 (12 '
                         'years of relevant work).\n'
                         'Maintained Airflow workflows and restored failed production data jobs. Implemented '
                         'cdc ingestion with schema evolution. Built production spark pipelines with '
                         'incremental recovery. Implemented automated data quality contracts.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 54,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Analytics; Power BI Data Analyst '
                         'Associate.\n'
                         'Career history: Business Intelligence Developer | Cobalt Group (fictional) | '
                         '2020–2026 (6 years of relevant work).\n'
                         'Scheduled nightly full-table exports. Monitored scheduled reports and escalated '
                         'pipeline failures. Built sql reporting extracts for dashboards. Coordinated '
                         'internal review meetings.',
              'macro_score': 3.0,
              'micro_score': 0.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 55,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Juniper Technologies (fictional) | 2015–2026 (11 '
                         'years of relevant work)\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 56,
              'cv_text': 'Senior Data Engineer\n'
                         'WORK HISTORY\n'
                         'Senior Data Engineer | Alder Services (fictional) | 2024–2026 (2 years of relevant '
                         'work)\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Engineering\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 57,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Analytics; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Business Intelligence Developer | Elm Technologies (fictional) | '
                         '2020–2026 (6 years of relevant work).\n'
                         'Maintained Airflow workflows and restored failed production data jobs. Developed '
                         'fault-tolerant incremental processing jobs using Apache Spark. Built '
                         'change-data-capture feeds that handled evolving source schemas. Maintained weekly '
                         'progress records.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 58,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Business Intelligence Developer | Elm Works (fictional) | '
                         '2014–2026 (12 years of relevant work).\n'
                         'Implemented cdc ingestion with schema evolution. Built production spark pipelines '
                         'with incremental recovery. Owned airflow orchestration and production incident '
                         'recovery. Maintained weekly progress records.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 59,
              'cv_text': 'Professional profile\n'
                         'Senior Data Engineer with 7 years of relevant experience.\n'
                         'Selected assignments at Meridian Services (fictional) (2019–2026):\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Academic background: Bachelor’s degree in Engineering.\n'
                         'Training: Power BI Data Analyst Associate.',
              'macro_score': 8.0,
              'micro_score': 7.0,
              'total_score': 15.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 60,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 4 years of relevant experience.\n'
                         'Selected assignments at Cobalt Group (fictional) (2022–2026):\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Academic background: Bachelor’s degree in Engineering.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 7.0,
              'micro_score': 7.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 61,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Juniper Works (fictional) | 2023–2026 (3 years '
                         'of relevant work)\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Engineering\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 62,
              'cv_text': 'Qualifications: Bachelor’s degree in Engineering; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Senior Data Engineer | Cypress Services (fictional) | 2025–2026 (1 '
                         'years of relevant work).\n'
                         'Watched reporting schedules and opened support tickets. Built production spark '
                         'pipelines with incremental recovery. Scheduled full-refresh batch exports. '
                         'Implemented automated data quality contracts.',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 63,
              'cv_text': 'Senior Data Engineer | Alder Group (fictional) | 2014–2026 (12 years of relevant '
                         'work)\n'
                         'Responsibilities: Built production spark pipelines with incremental recovery. '
                         'Owned airflow orchestration and production incident recovery. Built '
                         'change-data-capture feeds that handled evolving source schemas. Prepared handover '
                         'notes for colleagues.\n'
                         'Professional development: Databricks Data Engineer Professional\n'
                         'University qualification: Bachelor’s degree in Business Analytics',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 64,
              'cv_text': 'Qualifications: Bachelor’s degree in Engineering; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Business Intelligence Developer | Linden Technologies (fictional) '
                         '| 2020–2026 (6 years of relevant work).\n'
                         'Built change-data-capture feeds that handled evolving source schemas. Owned '
                         'airflow orchestration and production incident recovery. Built production spark '
                         'pipelines with incremental recovery. Implemented automated data quality contracts.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 65,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Analytics; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Senior Data Engineer | Harbour Technologies (fictional) | '
                         '2021–2026 (5 years of relevant work).\n'
                         'Owned airflow orchestration and production incident recovery. Built production '
                         'spark pipelines with incremental recovery. Implemented cdc ingestion with schema '
                         'evolution. Coordinated internal review meetings.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 66,
              'cv_text': 'Business Intelligence Developer | Meridian Services (fictional) | 2023–2026 (3 '
                         'years of relevant work)\n'
                         'Responsibilities: Built production spark pipelines with incremental recovery. '
                         'Monitored scheduled reports and escalated pipeline failures. Scheduled '
                         'full-refresh batch exports. Coordinated internal review meetings.\n'
                         'Professional development: Databricks Data Engineer Professional\n'
                         'University qualification: Bachelor’s degree in Engineering',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 67,
              'cv_text': 'Professional profile\n'
                         'Senior Data Engineer with 7 years of relevant experience.\n'
                         'Selected assignments at Harbour Group (fictional) (2019–2026):\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Built sql reporting extracts for dashboards.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Engineering.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 68,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Analytics; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Senior Data Engineer | Meridian Services (fictional) | 2022–2026 '
                         '(4 years of relevant work).\n'
                         'Built sql reporting extracts for dashboards. Monitored scheduled reports and '
                         'escalated pipeline failures. Built change-data-capture feeds that handled evolving '
                         'source schemas. Implemented automated data quality contracts.',
              'macro_score': 3.0,
              'micro_score': 3.0,
              'total_score': 6.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 69,
              'cv_text': 'Senior Data Engineer\n'
                         'WORK HISTORY\n'
                         'Senior Data Engineer | Cypress Technologies (fictional) | 2024–2026 (2 years of '
                         'relevant work)\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Coordinated internal review meetings.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 5.0,
              'micro_score': 2.0,
              'total_score': 7.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 70,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Elm Group (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         '- Scheduled full-refresh batch exports.\n'
                         '- Built sql reporting extracts for dashboards.\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Implemented automated data quality contracts.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Power BI Data Analyst Associate',
              'macro_score': 2.0,
              'micro_score': 1.0,
              'total_score': 3.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 71,
              'cv_text': 'Professional profile\n'
                         'Operations Assistant with 4 years of relevant experience.\n'
                         'Selected assignments at Linden Technologies (fictional) (2022–2026):\n'
                         '- Scheduled full-refresh batch exports.\n'
                         '- Built sql reporting extracts for dashboards.\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Business Analytics.\n'
                         'Training: Power BI Data Analyst Associate.',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 72,
              'cv_text': 'Qualifications: Bachelor’s degree in Engineering; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Senior Data Engineer | Meridian Technologies (fictional) | '
                         '2020–2026 (6 years of relevant work).\n'
                         'Built production spark pipelines with incremental recovery. Implemented cdc '
                         'ingestion with schema evolution. Owned airflow orchestration and production '
                         'incident recovery. Prepared handover notes for colleagues.',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 73,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'Business Intelligence Developer | Cypress Technologies (fictional) | 2024–2026 (2 '
                         'years of relevant work)\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Scheduled full-refresh batch exports.\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 74,
              'cv_text': 'Qualifications: Bachelor’s degree in Business Analytics; Power BI Data Analyst '
                         'Associate.\n'
                         'Career history: Senior Data Engineer | Cobalt Consulting (fictional) | 2019–2026 '
                         '(7 years of relevant work).\n'
                         'Built change-data-capture feeds that handled evolving source schemas. Wrote SQL '
                         'extracts for management reporting. Owned airflow orchestration and production '
                         'incident recovery. Prepared handover notes for colleagues.',
              'macro_score': 5.0,
              'micro_score': 4.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 75,
              'cv_text': 'Career summary — Operations Assistant\n'
                         'Bachelor’s degree in Engineering\n'
                         'Operations Assistant | Harbour Services (fictional) | 2025–2026 (1 years of '
                         'relevant work)\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Coordinated internal review meetings.\n'
                         'Certification / training: Power BI Data Analyst Associate',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 76,
              'cv_text': 'Senior Data Engineer\n'
                         'WORK HISTORY\n'
                         'Senior Data Engineer | Juniper Services (fictional) | 2016–2026 (10 years of '
                         'relevant work)\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Engineering\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 77,
              'cv_text': 'Senior Data Engineer\n'
                         'WORK HISTORY\n'
                         'Senior Data Engineer | Cobalt Services (fictional) | 2020–2026 (6 years of '
                         'relevant work)\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Implemented automated data quality contracts.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Engineering\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 78,
              'cv_text': 'Qualifications: Bachelor’s degree in Engineering; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Senior Data Engineer | Juniper Works (fictional) | 2017–2026 (9 '
                         'years of relevant work).\n'
                         'Maintained Airflow workflows and restored failed production data jobs. Implemented '
                         'cdc ingestion with schema evolution. Built production spark pipelines with '
                         'incremental recovery. Implemented automated data quality contracts.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 79,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Meridian Works (fictional) | 2022–2026 (4 years '
                         'of relevant work)\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Implemented automated data quality contracts.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 5.0,
              'micro_score': 3.0,
              'total_score': 8.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 80,
              'cv_text': 'Business Intelligence Developer | Harbour Technologies (fictional) | 2015–2026 (11 '
                         'years of relevant work)\n'
                         'Responsibilities: Maintained Airflow workflows and restored failed production data '
                         'jobs. Developed fault-tolerant incremental processing jobs using Apache Spark. '
                         'Implemented cdc ingestion with schema evolution. Maintained weekly progress '
                         'records.\n'
                         'Professional development: Databricks Data Engineer Professional\n'
                         'University qualification: Bachelor’s degree in Business Analytics',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 81,
              'cv_text': 'Professional profile\n'
                         'Senior Data Engineer with 3 years of relevant experience.\n'
                         'Selected assignments at Cobalt Services (fictional) (2023–2026):\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Engineering.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 7.0,
              'micro_score': 6.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 82,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Cobalt Consulting (fictional) | 2016–2026 (10 '
                         'years of relevant work)\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Engineering\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 10.0,
              'micro_score': 6.0,
              'total_score': 16.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 83,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; Power BI Data Analyst '
                         'Associate.\n'
                         'Career history: Business Intelligence Developer | Juniper Services (fictional) | '
                         '2016–2026 (10 years of relevant work).\n'
                         'Built production spark pipelines with incremental recovery. Built '
                         'change-data-capture feeds that handled evolving source schemas. Maintained Airflow '
                         'workflows and restored failed production data jobs. Maintained weekly progress '
                         'records.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 84,
              'cv_text': 'Senior Data Engineer | Cobalt Technologies (fictional) | 2021–2026 (5 years of '
                         'relevant work)\n'
                         'Responsibilities: Maintained Airflow workflows and restored failed production data '
                         'jobs. Built change-data-capture feeds that handled evolving source schemas. Built '
                         'production spark pipelines with incremental recovery. Implemented automated data '
                         'quality contracts.\n'
                         'Professional development: Databricks Data Engineer Professional\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 85,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 11 years of relevant experience.\n'
                         'Selected assignments at Alder Group (fictional) (2015–2026):\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Coordinated internal review meetings.\n'
                         'Academic background: Bachelor’s degree in Business Analytics.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 86,
              'cv_text': 'Qualifications: Bachelor’s degree in Computer Science; Databricks Data Engineer '
                         'Professional.\n'
                         'Career history: Business Intelligence Developer | Elm Services (fictional) | '
                         '2018–2026 (8 years of relevant work).\n'
                         'Developed fault-tolerant incremental processing jobs using Apache Spark. '
                         'Implemented cdc ingestion with schema evolution. Maintained Airflow workflows and '
                         'restored failed production data jobs. Implemented automated data quality '
                         'contracts.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 87,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 7 years of relevant experience.\n'
                         'Selected assignments at Juniper Technologies (fictional) (2019–2026):\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Academic background: Bachelor’s degree in Computer Science.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 10.0,
              'micro_score': 7.0,
              'total_score': 17.0,
              'grade': 3,
              'is_relevant': True},
             {'cv_id': 88,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'Business Intelligence Developer | Linden Works (fictional) | 2018–2026 (8 years of '
                         'relevant work)\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Owned airflow orchestration and production incident recovery.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 89,
              'cv_text': 'Business Intelligence Developer | Cypress Technologies (fictional) | 2020–2026 (6 '
                         'years of relevant work)\n'
                         'Responsibilities: Scheduled full-refresh batch exports. Watched reporting '
                         'schedules and opened support tickets. Developed fault-tolerant incremental '
                         'processing jobs using Apache Spark. Implemented automated data quality contracts.\n'
                         'Professional development: Power BI Data Analyst Associate\n'
                         'University qualification: Bachelor’s degree in Engineering',
              'macro_score': 6.0,
              'micro_score': 3.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 90,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'Business Intelligence Developer | Linden Technologies (fictional) | 2019–2026 (7 '
                         'years of relevant work)\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Maintained weekly progress records.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 8.0,
              'micro_score': 6.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 91,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Meridian Works (fictional) | 2021–2026 (5 years '
                         'of relevant work)\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Engineering\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 9.0,
              'micro_score': 4.0,
              'total_score': 13.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 92,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 1 years of relevant experience.\n'
                         'Selected assignments at Harbour Services (fictional) (2025–2026):\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Built sql reporting extracts for dashboards.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Academic background: Bachelor’s degree in Business Analytics.\n'
                         'Training: Power BI Data Analyst Associate.',
              'macro_score': 0.0,
              'micro_score': 1.0,
              'total_score': 1.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 93,
              'cv_text': 'Business Intelligence Developer | Cobalt Consulting (fictional) | 2025–2026 (1 '
                         'years of relevant work)\n'
                         'Responsibilities: Maintained Airflow workflows and restored failed production data '
                         'jobs. Scheduled nightly full-table exports. Built production spark pipelines with '
                         'incremental recovery. Implemented automated data quality contracts.\n'
                         'Professional development: Power BI Data Analyst Associate\n'
                         'University qualification: Bachelor’s degree in Computer Science',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 94,
              'cv_text': 'Professional profile\n'
                         'Business Intelligence Developer with 7 years of relevant experience.\n'
                         'Selected assignments at Cobalt Works (fictional) (2019–2026):\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Academic background: Bachelor’s degree in Engineering.\n'
                         'Training: Databricks Data Engineer Professional.',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 95,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Linden Works (fictional) | 2022–2026 (4 years of '
                         'relevant work)\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Built sql reporting extracts for dashboards.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'CREDENTIALS\n'
                         'Power BI Data Analyst Associate',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 96,
              'cv_text': 'Business Intelligence Developer\n'
                         'WORK HISTORY\n'
                         'Business Intelligence Developer | Alder Works (fictional) | 2020–2026 (6 years of '
                         'relevant work)\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Implemented cdc ingestion with schema evolution.\n'
                         '- Built production spark pipelines with incremental recovery.\n'
                         '- Implemented automated data quality contracts.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Databricks Data Engineer Professional',
              'macro_score': 9.0,
              'micro_score': 5.0,
              'total_score': 14.0,
              'grade': 2,
              'is_relevant': True},
             {'cv_id': 97,
              'cv_text': 'Career summary — Senior Data Engineer\n'
                         'Bachelor’s degree in Business Analytics\n'
                         'Senior Data Engineer | Linden Services (fictional) | 2023–2026 (3 years of '
                         'relevant work)\n'
                         '- Wrote SQL extracts for management reporting.\n'
                         '- Built change-data-capture feeds that handled evolving source schemas.\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Prepared handover notes for colleagues.\n'
                         'Certification / training: Databricks Data Engineer Professional',
              'macro_score': 3.0,
              'micro_score': 2.0,
              'total_score': 5.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 98,
              'cv_text': 'Career summary — Business Intelligence Developer\n'
                         'Bachelor’s degree in Computer Science\n'
                         'Business Intelligence Developer | Juniper Technologies (fictional) | 2024–2026 (2 '
                         'years of relevant work)\n'
                         '- Scheduled full-refresh batch exports.\n'
                         '- Developed fault-tolerant incremental processing jobs using Apache Spark.\n'
                         '- Maintained Airflow workflows and restored failed production data jobs.\n'
                         '- Implemented automated data quality contracts.\n'
                         'Certification / training: Power BI Data Analyst Associate',
              'macro_score': 4.0,
              'micro_score': 5.0,
              'total_score': 9.0,
              'grade': 1,
              'is_relevant': False},
             {'cv_id': 99,
              'cv_text': 'Operations Assistant\n'
                         'WORK HISTORY\n'
                         'Operations Assistant | Linden Services (fictional) | 2025–2026 (1 years of '
                         'relevant work)\n'
                         '- Scheduled full-refresh batch exports.\n'
                         '- Built sql reporting extracts for dashboards.\n'
                         '- Monitored scheduled reports and escalated pipeline failures.\n'
                         '- Maintained weekly progress records.\n'
                         'EDUCATION\n'
                         'Bachelor’s degree in Computer Science\n'
                         'CREDENTIALS\n'
                         'Power BI Data Analyst Associate',
              'macro_score': 2.0,
              'micro_score': 0.0,
              'total_score': 2.0,
              'grade': 0,
              'is_relevant': False},
             {'cv_id': 100,
              'cv_text': 'Professional profile\n'
                         'Project Support Coordinator with 3 years of relevant experience.\n'
                         'Selected assignments at Cypress Consulting (fictional) (2023–2026):\n'
                         '- Watched reporting schedules and opened support tickets.\n'
                         '- Built sql reporting extracts for dashboards.\n'
                         '- Scheduled nightly full-table exports.\n'
                         '- Maintained weekly progress records.\n'
                         'Academic background: Bachelor’s degree in Business Analytics.\n'
                         'Training: Power BI Data Analyst Associate.',
              'macro_score': 0.0,
              'micro_score': 0.0,
              'total_score': 0.0,
              'grade': 0,
              'is_relevant': False}]}}

GROUND_TRUTH_BY_JOB = {jid: {cv["cv_id"]: cv["grade"] for cv in job["cvs"]} for jid, job in DATA.items()}
