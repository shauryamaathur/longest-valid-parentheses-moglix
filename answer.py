class sol:
    def valid(self, s: str) -> int:
        st = [-1]
        res = 0

        for i, c in enumerate(s):
            if c == "(":
                st.append(i)
            else:
                st.pop()
                if not st:
                    st.append(i)
                else:
                    res = max(res, i - st[-1])

        return res


if __name__ == "__main__":
    sol = sol()

    print(sol.valid("(()"))
    print(sol.valid(")()())"))
    print(sol.valid(""))
