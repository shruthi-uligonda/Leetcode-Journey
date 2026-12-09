# Fruits Into Baskets

class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        left = 0
        basket = {}
        max_length = 0
        for right in range(len(fruits)):
            element = fruits[right]
            basket[element] = basket.get(element,0) + 1
            while len(basket) > 2:
                basket[fruits[left]] -= 1
                if basket[fruits[left]] == 0:
                    del basket[fruits[left]]
                left += 1
            length = right - left + 1
            max_length = max(max_length, length)
        return max_length
