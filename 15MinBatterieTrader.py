import math
Capacity   = 40         
MW_input   = 20          
MW_output  = 20          
step_hours = 0.25      
energy_in  = MW_input  * step_hours   
energy_out = MW_output * step_hours   
trade_fee_per_MWh = 0.13  



prices = [
68.00,65.08,65.33,62.11,
65.00,65.04,67.90,69.84,
69.66,68.31,69.36,68.70,
69.72,68.19,68.14,72.22,
68.29,70.43,76.08,81.32,
76.40,80.66,87.24,95.82,
87.15,92.60,107.80,113.12,
125.40,164.53,142.02,122.66,
181.00,123.17,108.99,86.29,
113.91,99.50,85.20,59.24,
83.85,74.99,68.48,52.28,
79.32,66.31,48.55,20.07,
41.88,34.99,22.86,16.54,
18.47,31.42,46.12,65.00,
14.89,67.00,83.23,91.00,
68.16,74.95,87.35,109.49,
74.89,98.23,114.50,148.99,
106.37,121.00,174.27,292.36,
232.16,222.31,158.18,139.33,
214.01,137.13,118.24,105.06,
119.51,110.58,100.98,99.67,
103.20,98.99,94.81,88.87,
105.00,99.21,93.99,89.00,
94.00,88.62,87.26,85.70
]

T = len(prices)
dp = {}
decision = {}
def solve(t, charge):
    if t == T:
        return 0

    if (t, charge) in dp:
        return dp[(t, charge)]

    price = prices[t]

    best_profit = solve(t+1, charge)
    best_action = "hold"

    fee_buy = energy_in * trade_fee_per_MWh
    if charge + energy_in <= Capacity:
        profit_buy = - price * energy_in - fee_buy + solve(t+1, charge + energy_in)
        if profit_buy > best_profit:
            best_profit = profit_buy
            best_action = "buy"

    fee_sell = energy_out * trade_fee_per_MWh
    if charge - energy_out >= 0:
        profit_sell = price * energy_out - fee_sell + solve(t+1, charge - energy_out)
        if profit_sell > best_profit:
            best_profit = profit_sell
            best_action = "sell"

    dp[(t, charge)] = best_profit
    decision[(t, charge)] = best_action
    return best_profit

max_profit = solve(0, 0)
charge = 0
money = 0

print("\n===== OPTIMALE 15-MIN-STRATEGIE MIT FEE =====\n")

for t in range(T):
    action = decision[(t, charge)]
    price = prices[t]

    hour = t // 4
    minute = (t % 4) * 15
    time_label = f"{hour:02d}:{minute:02d}"

    if action == "buy":
        fee = energy_in * trade_fee_per_MWh
        money -= price * energy_in + fee
        charge += energy_in
        print(f"{time_label}  BUY   {energy_in:.2f} MWh  @ {price}  Fee:{fee:.2f}")

    elif action == "sell":
        fee = energy_out * trade_fee_per_MWh
        money += price * energy_out - fee
        charge -= energy_out
        print(f"{time_label}  SELL  {energy_out:.2f} MWh @ {price}  Fee:{fee:.2f}")

    else:
        print(f"{time_label}  HOLD")

print("\nEnd-Ladestand:", round(charge,2), "MWh")
print("Maximaler Gewinn:", round(money,2), "€")
