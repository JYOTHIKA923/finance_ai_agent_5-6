def calculate_savings_goal(total_spent, goal_amount):
    remaining = goal_amount - total_spent

    if remaining <= 0:
        return "🎉 Goal achieved!"
    
    return f"💰 You need ₹{remaining} more to reach your goal."