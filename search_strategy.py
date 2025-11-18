from abc import ABC, abstractmethod
from typing import List, Optional


class SearchStrategy(ABC):
    @abstractmethod
    def find_max(self, array: List[float]) -> Optional[float]:
        pass
    
    @abstractmethod
    def find_min(self, array: List[float]) -> Optional[float]:
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        pass


class LinearSearchStrategy(SearchStrategy):
    def find_max(self, array: List[float]) -> Optional[float]:
        if not array:
            return None
        max_val = array[0]
        for value in array[1:]:
            if value > max_val:
                max_val = value
        return max_val
    
    def find_min(self, array: List[float]) -> Optional[float]:
        if not array:
            return None
        min_val = array[0]
        for value in array[1:]:
            if value < min_val:
                min_val = value
        return min_val
    
    def get_name(self) -> str:
        return "Linear Search (Лінійний пошук)"


class BinarySearchStrategy(SearchStrategy):
    def find_max(self, array: List[float]) -> Optional[float]:
        if not array:
            return None
        if self._is_sorted(array):
            return array[-1]
        else:
            return LinearSearchStrategy().find_max(array)
    
    def find_min(self, array: List[float]) -> Optional[float]:
        if not array:
            return None
        if self._is_sorted(array):
            return array[0]
        else:
            return LinearSearchStrategy().find_min(array)
    
    def _is_sorted(self, array: List[float]) -> bool:
        for i in range(len(array) - 1):
            if array[i] > array[i + 1]:
                return False
        return True
    
    def get_name(self) -> str:
        return "Binary Search (Бінарний пошук - для відсортованих масивів)"


class OptimizedSearchStrategy(SearchStrategy):
    def find_max(self, array: List[float]) -> Optional[float]:
        if not array:
            return None
        max_val = array[0]
        for value in array[1:]:
            if value > max_val:
                max_val = value
        return max_val
    
    def find_min(self, array: List[float]) -> Optional[float]:
        if not array:
            return None
        min_val = array[0]
        for value in array[1:]:
            if value < min_val:
                min_val = value
        return min_val
    
    def find_both(self, array: List[float]) -> tuple[Optional[float], Optional[float]]:
        if not array:
            return None, None
        min_val = max_val = array[0]
        for value in array[1:]:
            if value < min_val:
                min_val = value
            if value > max_val:
                max_val = value
        return min_val, max_val
    
    def get_name(self) -> str:
        return "Optimized Search (Оптимізований пошук - одночасний min/max)"

