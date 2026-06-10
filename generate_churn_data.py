import csv
import json
import random
import os
def generate_data(num_records=2000):
    first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Elizabeth", "William", "Linda",
                   "David", "Elizabeth", "Richard", "Barbara", "Joseph", "Susan", "Thomas", "Jessica", "Charles", "Sarah",
                   "Christopher", "Karen", "Daniel", "Nancy", "Matthew", "Lisa", "Anthony", "Betty", "Mark", "Margaret"]
    
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
                  "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
                  "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson"]
    payment_methods = ["Credit Card", "Bank Transfer", "PayPal", "Electronic Check"]
    tiers = ["Basic", "Standard", "Premium"]
    contracts = ["Month-to-Month", "One Year", "Two Year"]
    
    records = []
    
    for i in range(num_records):
        customer_id = f"CHURN-{1000 + i}"
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        age = random.randint(18, 75)
        
        # Determine subscription tier and contract type
        subscription_tier = random.choices(tiers, weights=[0.40, 0.40, 0.20])[0]
        contract_type = random.choices(contracts, weights=[0.55, 0.25, 0.20])[0]
        
        # Charges
        if subscription_tier == "Basic":
            monthly_charges = round(random.uniform(15.0, 25.0), 2)
        elif subscription_tier == "Standard":
            monthly_charges = round(random.uniform(30.0, 49.0), 2)
        else: # Premium
            monthly_charges = round(random.uniform(55.0, 89.0), 2)
            
        # Tenure based on contract type
        if contract_type == "Month-to-Month":
            tenure_months = random.randint(1, 24)
        elif contract_type == "One Year":
            tenure_months = random.randint(6, 36)
        else: # Two Year
            tenure_months = random.randint(12, 72)
            
        payment_method = random.choices(payment_methods, weights=[0.35, 0.30, 0.20, 0.15])[0]
        
        # Calculate a base probability of churn
        base_prob = 0.05
        
        # Contract type effect (major driver)
        if contract_type == "Month-to-Month":
            base_prob += 0.30
        elif contract_type == "Two Year":
            base_prob -= 0.03
            
        # Payment method effect
        if payment_method == "Electronic Check":
            base_prob += 0.08
            
        # Subscription tier effect
        if subscription_tier == "Basic":
            base_prob += 0.04
            
        # Tenure effect (early-stage users churn more)
        if tenure_months <= 3:
            base_prob += 0.15
        elif tenure_months <= 6:
            base_prob += 0.08
        elif tenure_months > 24:
            base_prob -= 0.05
            
        # Cap baseline probability between 0.02 and 0.90
        base_prob = max(0.02, min(0.90, base_prob))
        
        # Determine Churn first, then align usage and satisfaction features accordingly
        churn = 1 if random.random() < base_prob else 0
        
        # Skew other columns based on Churn status to enforce clear patterns
        if churn == 1:
            support_tickets = random.randint(3, 12)
            login_frequency = random.randint(0, 8)
            last_active_days = random.randint(10, 90)
            # Add some additional support call ticket logic
            if support_tickets > 6:
                monthly_charges += round(random.uniform(1.0, 5.0), 2)  # High charges + support tickets
        else:
            support_tickets = random.randint(0, 4)
            login_frequency = random.randint(8, 30)
            last_active_days = random.randint(0, 14)
            
        # Calculate total charges
        total_charges = round(monthly_charges * tenure_months, 2)
        
        record = {
            "customer_id": customer_id,
            "name": name,
            "age": age,
            "subscription_tier": subscription_tier,
            "contract_type": contract_type,
            "tenure_months": tenure_months,
            "monthly_charges": monthly_charges,
            "total_charges": total_charges,
            "support_tickets": support_tickets,
            "login_frequency": login_frequency,
            "last_active_days": last_active_days,
            "payment_method": payment_method,
            "churn": churn
        }
        records.append(record)
        
    return records
def save_to_files(records, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    csv_path = os.path.join(output_dir, "customer_churn_data.csv")
    json_path = os.path.join(output_dir, "customer_churn_data.json")
    
    # Save CSV
    if records:
        keys = records[0].keys()
        with open(csv_path, 'w', newline='', encoding='utf-8') as f:
            dict_writer = csv.DictWriter(f, fieldnames=keys)
            dict_writer.writeheader()
            dict_writer.writerows(records)
            
    # Save JSON
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(records, f, indent=2)
        
    print(f"Successfully generated {len(records)} customer records.")
    print(f"Saved CSV to: {csv_path}")
    print(f"Saved JSON to: {json_path}")
if __name__ == "__main__":
    output_dir = os.path.dirname(os.path.abspath(__file__))
    data = generate_data()
    save_to_files(data, output_dir)
