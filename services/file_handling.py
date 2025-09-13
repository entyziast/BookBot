import logging
import os

logger = logging.getLogger(__name__)


# Функция, возвращающая строку с текстом страницы и её размер
def _get_part_text(text: str, start: int, size: int) -> tuple[str, int]:
    ch=',.!:;?'
    ssize=size
    if len(text)<=size+start:
        ssize=len(text)-start
    else:
        for i in range (size+start-1,start,-1):
            if text[i] in ch and text[i+1] not in ch:
                break
            ssize-=1
    return [text[start: start + ssize],ssize]


# Функция, формирующая словарь книги
def prepare_book(path: str, page_size: int = 1050) -> dict[int, str]:
    book = {}
    file_opening = open(path, 'r', encoding='utf-8')
    file = file_opening.read()
    count = 1
    start = 0
    while start < len(file):
        page, size = _get_part_text(file, start, page_size)
        book[count] = page.lstrip()
        start += size
        count += 1

    return book