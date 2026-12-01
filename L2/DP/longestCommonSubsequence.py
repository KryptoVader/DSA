def longestCommonSubsequence(text1, text2):
    dp = [[0 for _ in range(len(text2)+1)] for _ in range(len(text1)+1)]

    for i in range(len(text1)):
        for j in range(len(text2)):
            if text1[i] == text2[j]:
                dp[i+1][j+1] = 1 + dp[i][j]

            else:
                dp[i+1][j+1] = max(dp[i+1][j], dp[i][j+1])

    return dp[-1][-1]