
import pandas as pd
from pathlib import Path


class ONETReference:

    def __init__(self, dataset_path=None):

        if dataset_path is None:
            dataset_path = (
                Path(__file__).parent.parent
                / "data"
                / "processed"
                / "onet_software_skills.csv"
            )

        self.dataset_path = Path(dataset_path)

        if not self.dataset_path.exists():
            raise FileNotFoundError(
                f"O*NET dataset not found: {self.dataset_path}"
            )

        self.data = pd.read_csv(self.dataset_path)

    def search_software(self, software_name):

        query = software_name.lower().strip()

        if not query:
            return self.data.iloc[0:0].copy()

        results = self.data[
            self.data["software_normalized"].str.contains(
                query,
                regex=False,
                na=False
            )
        ]

        return results.copy()

    def get_occupations(self, software_name):

        results = self.search_software(software_name)

        return sorted(results["title"].dropna().unique().tolist())

    def get_hot_technologies(self):

        return self.data[
            self.data["hot_technology"] == True
        ].copy()

    def get_in_demand_software(self):

        return self.data[
            self.data["in_demand"] == True
        ].copy()

    def get_software_by_occupation(self, occupation):

        query = occupation.lower().strip()

        return self.data[
            self.data["title"].str.lower().str.contains(
                query,
                regex=False,
                na=False
            )
        ].copy()
