class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        list3 = []
        onePointer = 0
        twoPointer = 0
        while onePointer < len(nums1) and twoPointer < len(nums2):
            if nums1[onePointer] <= nums2[twoPointer]:
                list3.append(nums1[onePointer])
                onePointer += 1
            else:
                list3.append(nums2[twoPointer])
                twoPointer +=1
        while onePointer < len(nums1):
            list3.append(nums1[onePointer])
            onePointer += 1
        while twoPointer < len(nums2):
            list3.append(nums2[twoPointer])
            twoPointer +=1
        length = len(list3) - 1
        if (length + 1) % 2 != 0:
            return list3[length // 2]
        else:
            lower = list3[math.floor(length/2)]
            upper = list3[math.ceil(length/2)]
            return (upper + lower) / 2        