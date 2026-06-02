from functools import lru_cache
import os

import toml


@lru_cache
def load_queries():
    base_path = "app/queries"
    all_queries = {}

    for filename in os.listdir(base_path):
        if filename.endswith(".toml"):
            file_path = os.path.join(base_path, filename)
            data = toml.load(file_path)

            # Merge ALL sections from the TOML file into all_queries
            for section_name, section_data in data.items():
                all_queries[section_name] = section_data

    return all_queries