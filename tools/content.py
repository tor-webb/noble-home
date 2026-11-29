"""All editable site content. Change text here, then run: python3 tools/build.py"""

SITE_URL = "https://tor-webb.github.io/noble-home/"   # change if you use your own domain
NAME = "Noble Homecare Solutions"
TAGLINE = "Care that feels like home"
EMAIL = "homecaresolutionsnoble@gmail.com"
CONTACTS = [("Kagure Njagi", "0748404461", "254748404461"),
            ("Pasquelina Wambui", "0795099966", "254795099966")]
WHATSAPP_CHANNEL_URL = "https://whatsapp.com/channel/0029VbDH2jN8kyyMjGuUWa2y"   # paste the official channel link to switch the button on

# Only add real feedback, with the person's written permission. No photos.
# Format: {"name": "Full Name or initials", "stars": 5, "text": "Their own words."},
# Confirmed by the business owner on 26 Nov 2026 as approved by the clients for use.
# "stars" is each client's rating out of 5 (owner instructed 5).
TESTIMONIALS = [
    {"name": "Kelvin Mutwiri", "stars": 5, "text": "Noble Homecare Solutions took care of my mother after her craniotomy when we needed support at home."},
    {"name": "James Njuguna", "stars": 5, "text": "The team was caring, respectful and attentive. We appreciate their dedication."},
    {"name": "Grace Mueni", "stars": 5, "text": "Finding compassionate homecare support made such a difference."},
    {"name": "Catherine Njogu", "stars": 5, "text": "Their communication and kindness made the experience easier."},
]

# slug, title, image, alt, summary, overview, who[], visit[], prepare[], urgent[], faqs[(q,a)]
SERVICES = [
 ("post-delivery-care", "Post-Delivery Care and Support", "post-delivery", "Caregiver with a mother holding her newborn",
  "Supportive care at home for mother and newborn.",
  "The weeks after birth bring recovery, feeding and many questions. We offer supportive care for mother and baby at home, subject to clinical assessment, our scope of practice and referral where needed.",
  ["Mothers recovering after a vaginal or caesarean birth", "Families who would like support with newborn care routines", "Parents who have been advised to arrange follow-up at home"],
  ["A conversation about the birth, recovery so far and your concerns", "General wellbeing checks for mother and baby, as appropriate", "Guidance on hygiene, rest, feeding support and newborn care", "Referral to a clinic or doctor if something needs review"],
  ["Discharge summary and clinic cards for mother and baby", "A list of prescribed medicines", "Your questions, written down"],
  ["Heavy bleeding, severe headache, vision changes, chest pain, difficulty breathing or fits in the mother", "Fever, or a wound that is red, hot or leaking", "A baby who is feeding poorly, very sleepy or hard to wake, breathing with difficulty, unusually hot or cold, or turning yellow or blue", "Thoughts of harming yourself or the baby"],
  [("Does this replace postnatal clinic visits?", "No. Please keep all scheduled postnatal and immunisation appointments."), ("When can support start?", "Contact us before or after discharge and we will discuss what is possible.")]),
 ("post-surgery-care", "Post-Surgery Care", "post-surgery", "Nurse helping an older woman stand up from a sofa",
  "Recovery support, monitoring and care coordination at home.",
  "After an operation, recovery continues at home. We support recovery, monitoring and care coordination in line with the plan given by your treating doctor.",
  ["People recently discharged after surgery", "Patients who need help following their discharge instructions", "Families who want support caring for someone who is recovering"],
  ["Review of discharge instructions and the prescribed plan", "Monitoring of general condition and recording observations", "Support with mobility, comfort and daily routines as agreed", "Communication with family and referral when review is needed"],
  ["Discharge summary and operation details", "Current prescriptions", "Follow-up appointment dates", "A clean, safe and comfortable space for recovery"],
  ["Heavy bleeding or a wound that opens", "Chest pain, difficulty breathing, or a painful swollen leg", "High fever, confusion or fainting", "Pain that is severe or rapidly getting worse"],
  [("Do you need my doctor's instructions?", "Yes. Care follows the plan from your treating team, so please share the discharge summary."), ("Can you help after major surgery?", "It depends on your needs. We assess each request and will tell you if hospital-level care is more suitable.")]),
 ("wound-care-and-dressing", "Wound Care and Dressing", "wound-care", "Nurse wrapping a bandage around a patient's hand",
  "Wound assessment and dressing changes within professional protocols.",
  "We provide wound assessment and dressing care at home within professional scope and protocols, and tell you when a wound needs medical review.",
  ["People with surgical wounds needing dressing changes", "People with slow-healing wounds already seen by a clinician", "Anyone who cannot easily travel for repeat dressings"],
  ["Looking at the wound and asking about pain and changes", "Cleaning and dressing as appropriate", "Recording progress", "Advice on keeping the dressing clean and dry, and referral if needed"],
  ["Any dressing instructions or prescriptions", "Details of allergies, including to plasters or antiseptics", "A clean, well-lit place to sit or lie"],
  ["Bleeding that does not stop with firm pressure", "Spreading redness, heat, swelling, pus or a bad smell", "Fever or feeling very unwell", "Skin turning black, or sudden severe pain"],
  [("Should I remove the old dressing first?", "No. Leave it in place unless a clinician has told you otherwise."), ("How often are dressings changed?", "This depends on the wound and the prescribed plan.")]),
 ("blood-pressure-checks", "Blood Pressure Check", "blood-pressure", "Nurse measuring blood pressure with a digital monitor",
  "Measurement, documentation and escalation of concerning readings.",
  "We measure and record blood pressure at home, and help you escalate readings that are concerning to the right clinician.",
  ["People advised by a clinician to monitor blood pressure", "Older adults who find clinic visits difficult", "Families who want a clear record to share with a doctor"],
  ["A few minutes of quiet rest before measuring", "One or more readings with a suitable cuff", "A written record of date, time and readings", "Advice to contact your doctor if readings are concerning"],
  ["Avoid exercise, caffeine and smoking for about 30 minutes beforehand", "Have your medicine list and past readings ready", "Wear sleeves that roll up easily"],
  ["Very high or very low readings with symptoms", "Chest pain, difficulty breathing or fainting", "Sudden weakness of the face, arm or leg, or trouble speaking", "Severe headache, confusion or vision changes"],
  [("Will you change my medicine?", "No. Medicine changes are made only by your prescribing clinician."), ("Can I have regular visits?", "Ask us about a schedule that suits your care plan.")]),
 ("elderly-care-and-home-support", "Elderly Care and Home Support", "elderly-care", "Nurse supporting an older man in a wheelchair",
  "Respectful assistance, routine support and family communication.",
  "We support older adults with respect and dignity: help with routines, monitoring and keeping family informed, as agreed.",
  ["Older adults who want to remain comfortably at home", "Family caregivers who need extra support", "People needing help with daily routines after illness"],
  ["Getting to know preferences and routines", "Agreed help with daily activities and comfort", "Observing changes in wellbeing", "Updates to family, with the person's consent"],
  ["A list of medicines and health contacts", "Notes on mobility, diet and daily habits", "Clear walkways and good lighting"],
  ["A fall with injury, head knock or inability to stand", "Sudden confusion, weakness or trouble speaking", "Chest pain or difficulty breathing", "Not waking normally"],
  [("Can a family member be present?", "Yes, family involvement is welcome."), ("Do you offer overnight or live-in care?", "Please ask us. Availability must be confirmed for your area and needs.")]),
 ("colostomy-care", "Colostomy Care", "colostomy", "Colostomy pouch",
  "Stoma care support and education for you and your family.",
  "We support people living with a colostomy through practical stoma care and education, according to individual needs and professional scope.",
  ["People with a new colostomy adjusting at home", "People having trouble with fit, leaks or skin comfort", "Family members learning how to help"],
  ["Discussion of your routine and concerns", "Checking the stoma and surrounding skin", "Support with emptying or changing the appliance", "Education and referral to your surgical team if needed"],
  ["Your usual stoma supplies", "Discharge notes and any stoma instructions", "A private, clean space"],
  ["Stoma turning dark, purple or black", "Severe abdominal pain, swelling or repeated vomiting", "No output with pain or bloating", "Heavy or persistent bleeding"],
  [("Do you supply stoma bags?", "Please ask us. Do not run out while waiting; keep your usual supplier."), ("Can you teach my family?", "Yes, education is part of the support, with your consent.")]),
 ("injection-administration", "Administration of Prescribed Injections", "injections", "Gloved hands securing an IV line on a patient's arm",
  "Prescribed injections given at home by qualified personnel.",
  "Injections are given only against a valid prescription, by appropriately qualified personnel working within their scope.",
  ["Patients prescribed a course of injections", "People who find repeat clinic visits difficult"],
  ["Checking the prescription, identity, medicine and allergies", "Giving the injection using safe technique", "Observation afterwards and recording the dose", "Safe disposal of sharps"],
  ["A current, valid prescription", "The medicine, stored as the pharmacist advised", "Your allergy history and medicine list"],
  ["Swelling of the face, lips or throat, or difficulty breathing", "Widespread rash with dizziness or fainting", "Fever or an injection site that becomes hot, swollen and painful"],
  [("Can you give an injection without a prescription?", "No."), ("Can every injection be given at home?", "No. Some need to be given in a health facility. We will tell you after reviewing the prescription.")]),
 ("blood-sugar-checks", "Blood Sugar Check", "blood-sugar", "Glucose meter and test strip showing a reading",
  "Glucose monitoring, recording and escalation.",
  "We check and record blood sugar at home and help escalate readings in line with clinical guidance.",
  ["People with diabetes who have been advised to monitor", "Older adults needing help with testing", "Families wanting a clear record for clinic visits"],
  ["Asking about meals, medicines and symptoms", "A finger-prick test using single-use lancets", "Recording the reading with date and time", "Advice to contact your clinician where needed"],
  ["Your glucose meter and strips, if you have them", "Your medicine list and past readings", "Ask us whether to test before or after eating"],
  ["Fainting, fits or being unable to wake", "Confusion, sweating and shaking that does not quickly improve with sugar (give nothing by mouth to someone who cannot swallow safely)", "Deep or fast breathing, repeated vomiting or severe drowsiness"],
  [("Is a home check a diagnosis?", "No. Diagnosis and treatment decisions are made by a clinician."), ("Will you adjust insulin?", "Only your prescriber decides changes to your treatment.")]),
 ("nasogastric-tube-feeding", "Nasogastric Tube Feeding", "ng-feeding", "Feeding tube, syringes and feeding supplies",
  "Tube feeding support following assessment and a prescribed plan.",
  "Nasogastric tube feeding is provided only after assessment and verification, following a prescribed feeding plan and safety procedures, by appropriately qualified personnel.",
  ["Patients discharged with a feeding tube and a prescribed plan", "Families who need support with safe feeding at home"],
  ["Review of the feeding plan", "Checking tube position and safety before any feed", "Giving feeds as prescribed, with the person suitably positioned", "Recording intake and observing tolerance"],
  ["The prescribed feeding plan and discharge notes", "Feeds and equipment as advised", "Contacts for the treating team"],
  ["Coughing, choking, breathing difficulty or blue lips during or after a feed: stop the feed", "Tube pulled out or moved: do not use it or push it back", "Repeated vomiting, swollen abdomen or fever"],
  [("Can a family member replace the tube?", "No. A tube should only be placed or replaced by trained clinical personnel."), ("Do you create the feeding plan?", "No. It comes from your treating clinician or nutritionist.")]),
]

# Articles live in content/articles/*.md (edited through Pages CMS, see ADMIN.md).

FAQS = [
 ("How do I book a visit?", "Send an enquiry from the Book a Visit page, or message either of our WhatsApp contacts. We will discuss your needs before confirming anything."),
 ("Which areas do you serve?", "We serve clients in Nairobi, Kenya. Tell us your general location and we will confirm whether we can reach you."),
 ("What happens on a visit?", "It depends on the service and the care plan. Each service page describes what a visit may involve."),
 ("How should I prepare?", "Have discharge notes, prescriptions and your medicine list ready, and a clean, quiet space."),
 ("How much does it cost?", "Cost depends on the service, visit frequency and location. Ask for a quotation before booking."),
 ("Is every service suitable for everyone?", "No. We assess each request and may advise a clinic or hospital instead."),
 ("Is there follow-up?", "Follow-up is agreed as part of your care plan."),
 ("How is my information handled?", "See our Privacy Policy. Please do not send detailed medical records through the website."),
 ("What about emergencies?", "We are not an emergency service. Call 999 or 112, or go to the nearest hospital."),
]
