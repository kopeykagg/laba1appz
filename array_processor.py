from typing import List, Optional
from sorting_strategy import SortingStrategy
from search_strategy import SearchStrategy


class ArrayProcessor:
    def __init__(self, sorting_strategy: SortingStrategy, search_strategy: SearchStrategy):
        self._sorting_strategy = sorting_strategy
        self._search_strategy = search_strategy
    
    def set_sorting_strategy(self, strategy: SortingStrategy):
        self._sorting_strategy = strategy
    
    def set_search_strategy(self, strategy: SearchStrategy):
        self._search_strategy = strategy
    
    def sort_array(self, array: List[float]) -> List[float]:
        return self._sorting_strategy.sort(array)
    
    def find_maximum(self, array: List[float]) -> Optional[float]:
        return self._search_strategy.find_max(array)
    
    def find_minimum(self, array: List[float]) -> Optional[float]:
        return self._search_strategy.find_min(array)
    
    def get_sorting_strategy_name(self) -> str:
        return self._sorting_strategy.get_name()
    
    def get_search_strategy_name(self) -> str:
        return self._search_strategy.get_name()

