from langchain_community.document_loaders import DirectoryLoader, TextLoader, PyMuPDFLoader, CSVLoader


def text_loader(path, encoding="utf-8"):
    dir_loader = DirectoryLoader(
        path,
        glob="**/*.txt",
        loader_cls=TextLoader,
        loader_kwargs={'encoding': encoding}
    )

    return dir_loader.load()


def pdf_loader(path):
    pdf_dir_loader = DirectoryLoader(
        path,
        glob="**/*.pdf",
        loader_cls=PyMuPDFLoader
    )

    return pdf_dir_loader.load()


def csv_loader(path):
    csv_dir_loader = DirectoryLoader(
        path,
        glob="**/*.csv",
        loader_cls=CSVLoader
    )

    return csv_dir_loader.load()


def all_loader(path, encoding="utf-8"):
    documents = []
    documents.extend(text_loader(path, encoding))
    documents.extend(pdf_loader(path))
    documents.extend(csv_loader(path))

    return documents

