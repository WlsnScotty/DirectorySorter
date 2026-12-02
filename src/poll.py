from pathlib import Path
import shutil

path_pictures = str(Path.home().joinpath("Pictures"))
path_videos = str(Path.home().joinpath("Videos"))
path_downloads = str(Path.home().joinpath("Downloads"))
path_documents = str(Path.home().joinpath("Documents"))
path_music = str(Path.home().joinpath("Music"))

def route(suffix, suffix2, path):
    if path.suffix == suffix:
        path_source = path + "/" + path.stem + suffix
        shutil.move(path, path_source)

def suffix_interpreter(file):

    if file.suffix == ".png" or file.suffix == ".jpg" or file.suffix == ".jpeg":
        path_source = path_pictures + "/" + file.stem + file.suffix
        shutil.move(file, path_source)

    elif file.suffix == ".mp4" or file.suffix == ".mkv" or file.suffix == ".avi" or file.suffix == ".flv":
        path_source = path_videos + "/" + file.stem + file.suffix
        shutil.move(file, path_source)


    elif file.suffix == ".zip" or file.suffix == ".tar" or file.suffix == ".gz" or file.suffix == ".bz2" or file.suffix == ".xz":
        path_source = path_downloads + "/Zipped/" + file.stem + file.suffix
        shutil.move(file, path_source)

    elif file.suffix == ".doc" or file.suffix == ".docx"  or file.suffix == ".pdf" or file.suffix == ".epub" or file.suffix == ".txt":
        path_source = path_documents + "/" + file.stem + file.suffix
        shutil.move(file, path_source)

    elif file.suffix == ".mp3" or file.suffix == ".opus":
        path_source = path_music + "/" + file.stem + file.suffix
        shutil.move(file, path_source)


def dir_poll(dir):
    dir_path = Path(dir)

    for file in dir_path.iterdir():
        if file.is_file():
            suffix_interpreter(file)