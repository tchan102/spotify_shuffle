import random 
from typing import List
class User:
    num_of_random_sequence = 5
    def __init__(self, recent_history:List[str] = [], playlist:List[str] = []) -> None:
        self.recent_history = recent_history
        self.playlist = playlist
    
    def shuffle(self, standard:bool) -> List[str]:
        if len(self.playlist) == 0:
            return []
        if standard:
            return self.standard_shuffle()
        else:
            return self.fewer_repeats()
        
    def standard_shuffle(self) -> List[str]:
        shuffled_result = random.sample(self.playlist, k=len(self.playlist))
        return shuffled_result
    
    def fewer_repeats(self) -> List[str]:
        random_sequences = [random.sample(self.playlist, k=len(self.playlist)) for _ in range(self.num_of_random_sequence)]
        
        random_sequences_including_freshness = [[sequence, self._freshness(sequence)] for sequence in random_sequences]
        freshest_sequence = random_sequences_including_freshness[0]
        
        for sequence in random_sequences_including_freshness:
            if sequence[1] > freshest_sequence[1]:
                freshest_sequence = sequence

        return freshest_sequence[0]
    
    def _freshness(self, sequence: List[str]) -> float:
        if len(sequence) == 0:
            return 0
        if len(self.recent_history) == 0:
            return len(sequence)
        
        freshness = len(sequence)
        recent_set = set(self.recent_history)
        
        for position, song in enumerate(sequence):
            if song in recent_set:
                penalty = 1 - (position / len(sequence))
                freshness -= penalty
        
        return freshness