# PreethPhool – AI Flower Order Management System

## Day 7 – Multi-Agent Workflow and Owner Approval

### Business Description

PreethPhool is a flower retail business that provides flower bouquets, floral arrangements, flower baskets and customized products for special occasions.

### Project Objective

To automate customer order collection, product validation, price calculation and order management using AI agents with human approval.

### Sales and Support Agent

Collects customer requirements, validates flower products and prepares draft orders.

### Operations Agent

Saves confirmed customer orders after receiving approval from the business owner.

### Human-in-the-Loop

The LangGraph workflow pauses using interrupt() and resumes after the owner approves or rejects the order.

### Duplicate Saving Experiment

Saving orders before interrupt() causes duplicate entries because LangGraph restarts the interrupted node when execution resumes.

Solution: Place save_order() inside the Operations node after owner approval.

### Agent Roles for Day 8

- Marketing Agent: Promotes flower collections, bouquets and special offers.
- Sales and Support Agent: Assists customers and collects order details.
- Operations Agent: Records approved orders and manages packing and delivery.

### Technologies Used

- Python
- LangChain
- LangGraph
- Groq API
- Pydantic
- CSV
- VS Code

### Conclusion

The system ensures that customer orders are confirmed and recorded only after approval from the business owner.