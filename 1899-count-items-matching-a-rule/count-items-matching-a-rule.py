class Solution(object):
    def countMatches(self, items, ruleKey, ruleValue):
        count = 0
        rule = {
             "type": 0,
             "color": 1,
              "name": 2
              }
        
        for i in items:
            if i[rule[ruleKey]] == ruleValue:
                count += 1
        return count
        