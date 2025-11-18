from abc import ABC, abstractmethod
from typing import List


class SortingStrategy(ABC):
    @abstractmethod
    def sort(self, array: List[float]) -> List[float]:
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        pass


class BubbleSortStrategy(SortingStrategy):
    def sort(self, array: List[float]) -> List[float]:
        arr = array.copy()
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr
    
    def get_name(self) -> str:
        return "Bubble Sort (Сортування бульбашкою)"


class QuickSortStrategy(SortingStrategy):
    def sort(self, array: List[float]) -> List[float]:
        arr = array.copy()
        self._quick_sort(arr, 0, len(arr) - 1)
        return arr
    
    def _quick_sort(self, arr: List[float], low: int, high: int):
        if low < high:
            pi = self._partition(arr, low, high)
            self._quick_sort(arr, low, pi - 1)
            self._quick_sort(arr, pi + 1, high)
    
    def _partition(self, arr: List[float], low: int, high: int) -> int:
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1
    
    def get_name(self) -> str:
        return "Quick Sort (Швидке сортування)"


class MergeSortStrategy(SortingStrategy):
    def sort(self, array: List[float]) -> List[float]:
        arr = array.copy()
        self._merge_sort(arr, 0, len(arr) - 1)
        return arr
    
    def _merge_sort(self, arr: List[float], left: int, right: int):
        if left < right:
            mid = (left + right) // 2
            self._merge_sort(arr, left, mid)
            self._merge_sort(arr, mid + 1, right)
            self._merge(arr, left, mid, right)
    
    def _merge(self, arr: List[float], left: int, mid: int, right: int):
        n1 = mid - left + 1
        n2 = right - mid
        
        L = [arr[left + i] for i in range(n1)]
        R = [arr[mid + 1 + j] for j in range(n2)]
        
        i = j = 0
        k = left
        
        while i < n1 and j < n2:
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
        
        while i < n1:
            arr[k] = L[i]
            i += 1
            k += 1
        
        while j < n2:
            arr[k] = R[j]
            j += 1
            k += 1
    
    def get_name(self) -> str:
        return "Merge Sort (Сортування злиттям)"

