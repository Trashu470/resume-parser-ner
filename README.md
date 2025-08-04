# Resume Parser using spaCy Named Entity Recognition (NER)

This project is a custom NER (Named Entity Recognition) model built using **spaCy**, trained specifically to extract key entities from resumes such as:

-  `NAME`
-  `DEGREE`
-  `COLLEGE`
-  `EXPERIENCE`(extendable)*
-  `CTC` (extendable)*

---

## Project Structure

SPACY_NER_RESUME_PARSER
│
├── data/
│ ├── train.py # Contains the annotated training data
│
├── output/
│ └── model-best/ # Trained spaCy model

├── scripts/
  └── ner_predict.py # Inference script for testing new texts
   └──ner_train.py # Training script for the NER model

├── README.md # Project documentation

├── requirements.txt # Project dependencies


---

##  Features

- Trained on *over 100 realistic and diverse resume examples*
- Handles **Indian and foreign names**, uncommon formats, tricky cases
- Easily extendable for more entities like `SKILLS`, `EMAIL`, `PHONE`
- Clean, production-ready structure

---

##  How to Run

### 1. Install Dependencies

```bash
pip install -r requirements.txt

Or manually:

pip install spacy

2. Train the Model
python ner_train.py
(This uses the examples in data/train.py)

3. Run Predictions
python ner_predict.py

#Modify the text inside the file to test any resume snippet.

Sample Output
Input: Rahul Singh completed his B.Tech in Computer Science from IIT Bombay.

**Output:**
- `Rahul Singh` → `NAME`
- `B.Tech in Computer Science` → `DEGREE`
- `IIT Bombay` → `COLLEGE`


#Tech Stack
Python 3.10+

spaCy (v3+)

Custom training data

Rule-based + machine learning-based NER

#### Future Improvements

- [ ] Add extraction for `EMAIL`, `PHONE`, `SKILLS`
- [ ] Integrate with PDF parser for real-world resume uploads
- [ ] Export extracted data to `JSON/CSV`
- [ ] Add UI or API endpoint for easy use


#Acknowledgements
This project was inspired by real-world freelancing needs in resume parsing and built entirely with open-source NLP tools.

#Author
Trashu
Python & NLP Enthusiast

#License
MIT License – free to use and modify.



