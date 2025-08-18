
import asyncio

from app.main.scraping.crawling_scraping.crawler import Crawler
from app.main.scraping.crawling_scraping.embeddingManager import EmbeddingManager


### Crawling and saving the chunks
def main(complexity):
    """
    This function crawls the URLs and saves the chunks in the db. For the sake of having small db, it will crawl a small set of links
    :return:
    """
    crawler = Crawler()

    if complexity != 'simple':
        asyncio.run(crawler.crawl_urls('german'))
        embed_manager = EmbeddingManager()
        embed_manager.create_and_persist_embeddings(collection_name='german_chunks', chunks=crawler.chunks)

        print("Done with German !!")
        asyncio.run(crawler.crawl_urls('english'))
        embed_manager.create_and_persist_embeddings(collection_name='english_chunks', chunks=crawler.chunks)
    else:
        asyncio.run(crawler.crawl())
        embed_manager = EmbeddingManager()
        embed_manager.create_and_persist_embeddings(collection_name='chunks', chunks=crawler.chunks)







if __name__ == '__main__':
    """
    simple : crawl some websites
    complex : crawl a large number of websites
    """
    main("simple")