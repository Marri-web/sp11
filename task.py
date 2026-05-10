class Solution:
    def canJump(self, nums: list[int]) -> bool:
        #Ініціалізуємо змінну для відстеження найдальшої досяжної точки
        max_reach = 0

        #Проходимо по масиву
        for i in range(len(nums)):
            #Перевіряємо, чи не застрягли
            if i > max_reach:
                return False

            #Жадібно оновлюємо max_reach
            max_reach = max(max_reach, i + nums[i])

            #Оптимізація
            if max_reach >= len(nums) - 1:
                return True

        return True


#Тестування алгоритму
sol = Solution()

print("Перевірка алгоритму Jump Game ")

nums1 = [2, 3, 1, 1, 4]
print(f"Приклад 1: Input {nums1} -> Output: {sol.canJump(nums1)}")

nums2 = [3, 2, 1, 0, 4]
print(f"Приклад 2: Input {nums2} -> Output: {sol.canJump(nums2)}")