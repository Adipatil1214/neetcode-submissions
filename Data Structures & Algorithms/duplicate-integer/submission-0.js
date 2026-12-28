class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        let visited = new Set()
        for(const num of nums ){
            if (visited.has(num)){
                return true
            }
            if (num != visited){
            visited.add(num)
            }
            console.log(visited)
        }
        
        return false

    }
}
