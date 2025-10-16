## Step1:- Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate # To activate the virtual environment
```
## Step2:- Install dependencies inside virtual environment

```bash
pip install -r requirements.txt
```

## Step3 Run log_generator.py file to generate random logs 
```bash
python3 log_generator.py
```

## Step4 Run webScrapping.py to fetch details from website
```bash
python3 webScrapping.py
```

## Step5 Run dataProcessing.py to analyze and visualize sample log file
```bash
python3 dataProcessing.py
```