import pandas as pd
# dates_inject: A list of dates on which the gas is being injected into the storage facility.
# prices_inject: A list of prices of gas on each of the injection dates.
# dates_withdraw: A list of dates on which the gas is being withdrawn from the storage facility.
# prices_withdraw: A list of prices of gas on each of the withdrawal dates.
# rate: The rate of gas in cubic feet per day to be withdrawn or stored. 
# storage_cost_rate: A fixed monthly fee to store the gas
# total_vol: The total volume of gas in cubic feet that can be stored.
# injection_withdrawal_cost_rate: The injection/withdrawal cost of gas in dollars per cubic foot.

def price_contract(dates_inject, prices_inject, dates_withdraw, prices_withdraw, rate, storage_cost_rate, total_vol, injection_withdrawal_cost_rate):
    volume = 0 
    cash_in = 0 
    cash_out = 0
    full_list_dates = sorted((dates_inject+dates_withdraw))
    for i in range(len(full_list_dates)):
        start_date = full_list_dates[i]
        if start_date in dates_inject:
            if volume <= total_vol-rate:
                volume = volume + rate 
                cash_out = cash_out+rate*prices_inject[dates_inject.index(start_date)]
                injection_cost = rate*injection_withdrawal_cost_rate
                cash_out = cash_out + injection_cost
            else:
                print("Injection is not possible due to volume being higher than total volume.")
        elif start_date in dates_withdraw:
            if volume>= rate:
                volume = volume-rate
                cash_in = rate*prices_withdraw[dates_withdraw.index(start_date)]
                withdrawl_cost = rate*injection_withdrawal_cost_rate
                cash_in = cash_in - withdrawl_cost
            else:
                print("Cannot extract when volume available is less than the rate provided.")
            
        return cash_in-cash_out-storage_cost_rate
                





    
