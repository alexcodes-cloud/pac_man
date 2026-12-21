import json
from pathlib import Path
import pygame
from errors.errors import ImageLoadingError


class Loader:
    """
        Provides utilities for loading configuration and data files.
    """

    @staticmethod
    def load_commented_json(file_path: str | Path) -> dict:
        """
            Load a JSON file while ignoring lines starting with '#'.

            Args:
                file_path (str): Path to the JSON file.

            Returns:
                dict: Parsed JSON data if loading succeeds, otherwise an
                    empty dictionary.

            Rasises:
                raise a ValueError if the loading process failed,
                    or the file content is not a valid python dict
        """
        try:
            file = Path(file_path)

            with file.open("r") as f:
                valid_lines = ""

                for line in f:
                    if line.lstrip().startswith(("#", "//")):
                        continue

                    valid_lines += line

            data = json.loads(valid_lines)

            if not isinstance(data, dict):
                raise ValueError(
                    f"Warning: Expected a JSON object in '{file_path}'."
                )

            return data

        except OSError as e:
            raise ValueError(
                f"Warning: Could not read '{file_path}': "
                f"{e.strerror or e}"
            )

        except json.JSONDecodeError as e:
            raise ValueError(
                f"Warning: Invalid JSON in '{file_path}' "
                f"at line {e.lineno}, column {e.colno}: {e.msg}"
            )

    @staticmethod
    def load_image(image_path: str | Path) -> pygame.Surface:
        """
            Load an image from the given path

            args:
                image_path str: the image path in the disck
            returns:
                pygame Surface obj for the loaded image.
            raises:
                ImageLoadingError: in case the image faild to load
        """

        try:
            return pygame.image.load(image_path)

        except pygame.error as e:
            raise ImageLoadingError(
                "Faild to load the given image path", image_path,
                "\nBecause of: ", e
            )
        except OSError as e:
            raise ImageLoadingError(
                "Faild to load the given image path", image_path,
                "\nBecause of: ", e.strerror or e
            )
        except Exception as e:
            raise ImageLoadingError(
                "Unexpected error while loading the given image path",
                image_path,
                "\nlogs: \n", e
            )
