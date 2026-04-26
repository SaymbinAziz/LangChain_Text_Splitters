from langchain_experimental.text_splitter import SemanticChunker
from langchain_mistralai.embeddings import MistralAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

text_splitter = SemanticChunker(
    MistralAIEmbeddings(), breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=3
)

sample = """
Engineers were testing new systems in the lab, checking circuits and updating software for the next release. The monitors were glowing, and the room smelled of solder and warm plastic. The FIFA World Cup is the biggest football event on the planet. Fans from every continent watch the matches and support their national teams.

Pollution is a serious threat to our environment and health. It damages nature and creates smog in cities and villages. When pollution levels rise, they leave behind illness and worry. To control pollution, we need strict rules, active monitoring systems, and participation from citizens who care about clean air and water.
"""

docs = text_splitter.create_documents([sample])
print(len(docs))
print(docs)

