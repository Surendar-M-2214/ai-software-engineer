deal_sizes = [15, 8, 45, 120, 30, 5, 75, 90, 10]
print(f"Original Deals: {deal_sizes}")
greater_deals=[x*1000 for x in deal_sizes if x>20]
greater_deals.sort(reverse=True)
print(f"Deals greater than 20:  {greater_deals}")

biggets_deal,second_biggest,*remaining_deals=greater_deals
print(f"Top Deal: {biggets_deal:,}")
print(f"Second Biggest Deal: {second_biggest:,}")
print(f"Remaining Deals: {remaining_deals}")
print(f"Total Remaining Deals: {len(remaining_deals)}")


