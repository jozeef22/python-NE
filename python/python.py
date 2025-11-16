def Calculate(x0, f_str, df_str, lim=10**-4, max_roll=20):
    print("i\t   xi\t\t|xi+1 - xi|")
    print("--------------------------------")
    def f(x):
        return eval(f_str)

    def df(x):
        return eval(df_str)

    for i in range(max_roll):
        fx = f(x0)
        dfx = df(x0)
        if dfx == 0:
            print("Derivative is zero")
            break

        x1 = x0 - fx / dfx
        error = abs(x1 - x0)

        print(f"{i}\t{x0:.6f}\t{error if i>0 else 0:.6f}")

        if error < lim:
            print("--------------------------------")
            print(f"Root ≈ {x1:.6f}")
            return x1

        x0 = x1

    print("Did not converge")
    return None

f_input = input("Enter f(x): ")
df_input = input("Enter f'(x): ")

Calculate(x0=2, f_str=f_input, df_str=df_input)