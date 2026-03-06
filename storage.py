import uuid


class InMemoryStorage:

    def __init__(self):
        self.candidates = {}

    def add_candidate(self, candidate_data: dict):

        candidate_id = str(uuid.uuid4())

        self.candidates[candidate_id] = candidate_data

        return candidate_id

    def get_all(self):
        return self.candidates

    def get_by_id(self, candidate_id: str):
        return self.candidates.get(candidate_id)

    def delete(self, candidate_id: str):

        if candidate_id in self.candidates:
            return self.candidates.pop(candidate_id)

        return None


storage = InMemoryStorage()