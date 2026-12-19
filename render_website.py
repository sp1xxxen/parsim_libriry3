from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
from jinja2 import Environment, FileSystemLoader, select_autoescape
from livereload import Server
import os
from more_itertools import chunked


def rebuild():
    os.makedirs("pages", exist_ok=True)
    with open("book.json", "r", encoding="UTF-8") as my_file:
        books_json = my_file.read()
    books = json.loads(books_json)


    env = Environment(
        loader=FileSystemLoader('.'),
        autoescape=select_autoescape(['html', 'xml'])
    )

    template = env.get_template('template.html')
    book_on_page = 10
    books_pages = list(chunked(books, book_on_page))
    for number, book_page in enumerate(books_pages):
        rendered_page = template.render(
            books = book_page,
            pages_count = len(books_pages),
            current_count = number+1
        )

        with open(f'./pages/index{number+1}.html', 'w', encoding="utf8") as file:
            file.write(rendered_page)

rebuild()
server = Server()
server.watch('template.html', rebuild)
server.serve(root='.', default_filename="./pages/index1.html")