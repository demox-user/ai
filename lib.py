
sudo apt update && sudo apt install -y python3 python3-pip python3-venv build-essential && python3 -m venv ~/ai-python && ~/ai-python/bin/python -m pip install --upgrade pip setuptools wheel && ~/ai-python/bin/python -m pip install nltk chatterbot chatterbot-corpus && ~/ai-python/bin/python -m nltk.downloader punkt punkt_tab wordnet stopwords
