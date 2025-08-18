import asyncio

from crawl4ai import AsyncWebCrawler
from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter
from urllib.parse import urlparse
from collections import deque


def remove_path_from_url(url):
    """
    Remove the path from a URL and return the scheme and domain only.
    :param url:  URL to remove the path from
    :return:  URL with only the scheme and domain
    """
    # Parse the URL into components
    parsed_url = urlparse(url)
    # Reconstruct the URL with only the scheme and domain
    return f"{parsed_url.scheme}://{parsed_url.netloc}"

class Crawler:


    def __init__(self):
        self.chunks = []
        self.visited = set()
        headers_to_split_on = [("#", "Header 1"), ("##", "Header 2"), ("###", "Header 3"), ("####", "Header 4")]
        self.text_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
        self.second_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=50,
            length_function=len,
            add_start_index=True
        )

    async def crawl(self):
        """
        This method crawls the URLs in the list: ex_de_urls and saves the chunks.
        :return:
        """
        async with AsyncWebCrawler(verbose=True) as crawler:
            for url in ex_de_urls:
                result = await crawler.arun(url)
                doc = result.markdown
                headers_to_split_on = [("#", "Header 1"), ("##", "Header 2"), ("###", "Header 3"), ("####", "Header 4")]
                text_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
                sections = text_splitter.split_text(doc)
                self.chunks.extend(self.second_splitter.split_documents(sections))


    async def crawl_urls(self, url_language):
      """
      This method crawls the URLs in the queue and saves the chunks. All links found in the pages are added to the queue.
      It basically acts as a BFS crawler.

      :param url_language: The language of the URLs to crawl. Either 'german' or 'english'
      :return: None
      """
      self.chunks.clear()
      self.visited.clear()
      if url_language == 'german':
          urls_to_visit = set(german_uni_queue)
      else:
          urls_to_visit = set(en_uni_queue)

      queue = deque(urls_to_visit)
      async with (AsyncWebCrawler(verbose=False) as crawler):

         while queue:
             url = queue.popleft()
             if url in self.visited:
                 continue
             print(f"Visiting1 {url}")
             result = await crawler.arun(url, css_selector="#main-content, #site-content, #content")

             self.visited.add(url)
             if result.markdown:
               self.split_and_save(result.markdown)

             links_a = result.links
             if 'internal' not in links_a:
                 continue
             links = links_a['internal']

             for link_href in links:
                 link = link_href['href']
                 if 'http' not in link:
                     link = remove_path_from_url(url) + link
                 if link in self.visited or link in urls_to_visit or 'https://www.uni-saarland.de#collapse' in link:
                     continue
                 if self.links_to_visit(link):
                     # Add to URLs to visit
                     queue.append(link)


    def links_to_visit(self, link):
        """
        This method checks if a link should be visited or not.
        :param link:  The link to check
        :return:  True if the link should be visited, False otherwise
        """

        if 'archiv' in link:
            return False

        links = [
            "https://saarland-informatics-campus.de/en/studium-studies/",
            "https://saarland-informatics-campus.de/studium-studies/",
            "https://www.uni-saarland.de/studium/",
            "https://www.uni-saarland.de/en/study/",
            "https://www.uni-saarland.de/studieren/",
            "https://www.uni-saarland.de/en/studies/"]

        for l in links:
            if l in link:
                return True

        return False


    def split_and_save(self, doc) :
        """
        This method splits the document into sections and then into chunks and saves the chunks.
        :param doc:  The document to split and save
        :return:  None
        """
        sections = self.text_splitter.split_text(doc)
        self.chunks.extend(self.second_splitter.split_documents(sections))




german_uni_queue = [
    "https://www.uni-saarland.de/studium/angebot.html",
    "https://www.uni-saarland.de/studium/angebot.html",
    "https://www.uni-saarland.de/studium/orientierung.html",
    "https://www.uni-saarland.de/studium/bewerbung.html",
    "https://www.uni-saarland.de/studium/nach.html",
    "https://www.uni-saarland.de/studium/organisation.html",
    "https://www.uni-saarland.de/studium/campus.html",
    "https://www.uni-saarland.de/studium/beratung.html",
    "https://saarland-informatics-campus.de/studium-studies/",


   ]

en_uni_queue = [
    "https://www.uni-saarland.de/en/study/programmes.html",
    "https://www.uni-saarland.de/en/study/prospective.html"
    "https://www.uni-saarland.de/en/study/organisation.html",
    "https://www.uni-saarland.de/en/study/application.html",
    "https://www.uni-saarland.de/en/study/after.html",
    "https://www.uni-saarland.de/en/study/campus.html",
    "https://www.uni-saarland.de/en/study/advice.html",
    "https://saarland-informatics-campus.de/en/studium-studies/"
   ]


ex_de_urls = [
    "https://saarland-informatics-campus.de/studium-studies/#studienangebot",

    "https://saarland-informatics-campus.de/studium-studies/bachelor-deutsch/#Informatik",
    "https://saarland-informatics-campus.de/studium-studies/bachelor-deutsch/#Bioinformatik",
    "https://saarland-informatics-campus.de/studium-studies/bachelor-deutsch/#Computerlinguistik",
    "https://saarland-informatics-campus.de/studium-studies/bachelor-deutsch/#Cybersicherheit",
    "https://saarland-informatics-campus.de/studium-studies/data-science-and-artificial-intelligence-bachelor/",
    "https://saarland-informatics-campus.de/bsc-mathe-informatik/",
    "https://saarland-informatics-campus.de/studium-studies/bachelor-deutsch/#Medieninformatik",
    "https://saarland-informatics-campus.de/studium-studies/bachelor-deutsch/#Wirtschaftsinformatik",
    "https://saarland-informatics-campus.de/studium-studies/master-deutsch/#Informatik",
    "https://saarland-informatics-campus.de/studium-studies/master-deutsch/#Bioinformatik",
    "https://saarland-informatics-campus.de/studium-studies/master-deutsch/#Cybersicherheit",
    "https://saarland-informatics-campus.de/studium-studies/data-science-and-artificial-intelligence-master/",
    "https://saarland-informatics-campus.de/studium-studies/master-deutsch/#Embedded_Systems",
    "https://saarland-informatics-campus.de/studium-studies/master-deutsch/#Language_and_Communication_Technologies",
    "https://saarland-informatics-campus.de/studium-studies/master-deutsch/#Language_Science_and_Technology",
    "https://saarland-informatics-campus.de/msc-mathe-informatik/",
    "https://saarland-informatics-campus.de/studium-studies/master-deutsch/#Medieninformatik",
    "https://saarland-informatics-campus.de/msc-visual-computing",
    "https://saarland-informatics-campus.de/studium-studies/master-deutsch/#Visual_Computing",
    "https://saarland-informatics-campus.de/studium-studies/master-deutsch/#Wirtschaftsinformatik",
    "https://saarland-informatics-campus.de/lehramt-informatik/",
    "https://saarland-informatics-campus.de/en/computerscience-course/",
    "https://cysec.uni-saarland.de/bachelor/cybersecurity/",
    "https://www.uni-saarland.de/studium/bewerbung/immatrikulation.html",
    "https://www.uni-saarland.de/studium/bewerbung/grundstaendig/oertlich.html",
    "https://saarland-informatics-campus.de/studium-studies/master-deutsch/",
    "https://www.uni-saarland.de/studium/angebot/master.html",
    "https://saarland-informatics-campus.de/forschung-research/#promotion",
    "https://www.uni-saarland.de/international/in.html",
    "https://saarland-informatics-campus.de/studium-studies/service-und-support/",
    "https://saarland-informatics-campus.de/studium-studies/10-gruende-in-saarbruecken-zu-studieren/"
]


































