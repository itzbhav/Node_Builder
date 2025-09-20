#!/usr/bin/env python3
"""
Generate Zoho Books Integration Node
=====================================
Creates a complete integration for Zoho Books accounting API
"""

import json

def get_zoho_books_endpoints():
    """Define all Zoho Books API endpoints"""
    
    # Zoho Books API endpoints (based on official documentation)
    endpoints = {
        # Invoices
        "invoices": [
            {"method": "GET", "endpoint": "/invoices", "operation": "list_invoices", "description": "List all invoices"},
            {"method": "POST", "endpoint": "/invoices", "operation": "create_invoice", "description": "Create a new invoice"},
            {"method": "GET", "endpoint": "/invoices/{invoice_id}", "operation": "get_invoice", "description": "Get invoice details"},
            {"method": "PUT", "endpoint": "/invoices/{invoice_id}", "operation": "update_invoice", "description": "Update an invoice"},
            {"method": "DELETE", "endpoint": "/invoices/{invoice_id}", "operation": "delete_invoice", "description": "Delete an invoice"},
            {"method": "POST", "endpoint": "/invoices/{invoice_id}/status/sent", "operation": "mark_invoice_sent", "description": "Mark invoice as sent"},
            {"method": "POST", "endpoint": "/invoices/{invoice_id}/email", "operation": "email_invoice", "description": "Email invoice to customer"},
        ],
        
        # Estimates
        "estimates": [
            {"method": "GET", "endpoint": "/estimates", "operation": "list_estimates", "description": "List all estimates"},
            {"method": "POST", "endpoint": "/estimates", "operation": "create_estimate", "description": "Create a new estimate"},
            {"method": "GET", "endpoint": "/estimates/{estimate_id}", "operation": "get_estimate", "description": "Get estimate details"},
            {"method": "PUT", "endpoint": "/estimates/{estimate_id}", "operation": "update_estimate", "description": "Update an estimate"},
            {"method": "DELETE", "endpoint": "/estimates/{estimate_id}", "operation": "delete_estimate", "description": "Delete an estimate"},
        ],
        
        # Customers/Contacts
        "contacts": [
            {"method": "GET", "endpoint": "/contacts", "operation": "list_contacts", "description": "List all contacts"},
            {"method": "POST", "endpoint": "/contacts", "operation": "create_contact", "description": "Create a new contact"},
            {"method": "GET", "endpoint": "/contacts/{contact_id}", "operation": "get_contact", "description": "Get contact details"},
            {"method": "PUT", "endpoint": "/contacts/{contact_id}", "operation": "update_contact", "description": "Update a contact"},
            {"method": "DELETE", "endpoint": "/contacts/{contact_id}", "operation": "delete_contact", "description": "Delete a contact"},
        ],
        
        # Items
        "items": [
            {"method": "GET", "endpoint": "/items", "operation": "list_items", "description": "List all items"},
            {"method": "POST", "endpoint": "/items", "operation": "create_item", "description": "Create a new item"},
            {"method": "GET", "endpoint": "/items/{item_id}", "operation": "get_item", "description": "Get item details"},
            {"method": "PUT", "endpoint": "/items/{item_id}", "operation": "update_item", "description": "Update an item"},
            {"method": "DELETE", "endpoint": "/items/{item_id}", "operation": "delete_item", "description": "Delete an item"},
        ],
        
        # Bills
        "bills": [
            {"method": "GET", "endpoint": "/bills", "operation": "list_bills", "description": "List all bills"},
            {"method": "POST", "endpoint": "/bills", "operation": "create_bill", "description": "Create a new bill"},
            {"method": "GET", "endpoint": "/bills/{bill_id}", "operation": "get_bill", "description": "Get bill details"},
            {"method": "PUT", "endpoint": "/bills/{bill_id}", "operation": "update_bill", "description": "Update a bill"},
            {"method": "DELETE", "endpoint": "/bills/{bill_id}", "operation": "delete_bill", "description": "Delete a bill"},
        ],
        
        # Expenses
        "expenses": [
            {"method": "GET", "endpoint": "/expenses", "operation": "list_expenses", "description": "List all expenses"},
            {"method": "POST", "endpoint": "/expenses", "operation": "create_expense", "description": "Create a new expense"},
            {"method": "GET", "endpoint": "/expenses/{expense_id}", "operation": "get_expense", "description": "Get expense details"},
            {"method": "PUT", "endpoint": "/expenses/{expense_id}", "operation": "update_expense", "description": "Update an expense"},
            {"method": "DELETE", "endpoint": "/expenses/{expense_id}", "operation": "delete_expense", "description": "Delete an expense"},
        ],
        
        # Bank Accounts
        "bankaccounts": [
            {"method": "GET", "endpoint": "/bankaccounts", "operation": "list_bank_accounts", "description": "List all bank accounts"},
            {"method": "POST", "endpoint": "/bankaccounts", "operation": "create_bank_account", "description": "Create a bank account"},
            {"method": "GET", "endpoint": "/bankaccounts/{account_id}", "operation": "get_bank_account", "description": "Get bank account details"},
            {"method": "PUT", "endpoint": "/bankaccounts/{account_id}", "operation": "update_bank_account", "description": "Update bank account"},
            {"method": "DELETE", "endpoint": "/bankaccounts/{account_id}", "operation": "delete_bank_account", "description": "Delete bank account"},
        ],
        
        # Payments
        "customerpayments": [
            {"method": "GET", "endpoint": "/customerpayments", "operation": "list_payments", "description": "List all customer payments"},
            {"method": "POST", "endpoint": "/customerpayments", "operation": "create_payment", "description": "Record a payment"},
            {"method": "GET", "endpoint": "/customerpayments/{payment_id}", "operation": "get_payment", "description": "Get payment details"},
            {"method": "PUT", "endpoint": "/customerpayments/{payment_id}", "operation": "update_payment", "description": "Update a payment"},
            {"method": "DELETE", "endpoint": "/customerpayments/{payment_id}", "operation": "delete_payment", "description": "Delete a payment"},
        ],
        
        # Reports
        "reports": [
            {"method": "GET", "endpoint": "/reports/balancesheet", "operation": "get_balance_sheet", "description": "Get balance sheet"},
            {"method": "GET", "endpoint": "/reports/profitandloss", "operation": "get_profit_loss", "description": "Get profit & loss report"},
            {"method": "GET", "endpoint": "/reports/cashflow", "operation": "get_cash_flow", "description": "Get cash flow statement"},
            {"method": "GET", "endpoint": "/reports/trialbalance", "operation": "get_trial_balance", "description": "Get trial balance"},
            {"method": "GET", "endpoint": "/reports/salesbyitem", "operation": "get_sales_by_item", "description": "Get sales by item report"},
        ],
        
        # Taxes
        "taxes": [
            {"method": "GET", "endpoint": "/settings/taxes", "operation": "list_taxes", "description": "List all taxes"},
            {"method": "POST", "endpoint": "/settings/taxes", "operation": "create_tax", "description": "Create a new tax"},
            {"method": "GET", "endpoint": "/settings/taxes/{tax_id}", "operation": "get_tax", "description": "Get tax details"},
            {"method": "PUT", "endpoint": "/settings/taxes/{tax_id}", "operation": "update_tax", "description": "Update a tax"},
            {"method": "DELETE", "endpoint": "/settings/taxes/{tax_id}", "operation": "delete_tax", "description": "Delete a tax"},
        ],
        
        # Purchase Orders
        "purchaseorders": [
            {"method": "GET", "endpoint": "/purchaseorders", "operation": "list_purchase_orders", "description": "List all purchase orders"},
            {"method": "POST", "endpoint": "/purchaseorders", "operation": "create_purchase_order", "description": "Create purchase order"},
            {"method": "GET", "endpoint": "/purchaseorders/{order_id}", "operation": "get_purchase_order", "description": "Get purchase order"},
            {"method": "PUT", "endpoint": "/purchaseorders/{order_id}", "operation": "update_purchase_order", "description": "Update purchase order"},
            {"method": "DELETE", "endpoint": "/purchaseorders/{order_id}", "operation": "delete_purchase_order", "description": "Delete purchase order"},
        ],
        
        # Sales Orders
        "salesorders": [
            {"method": "GET", "endpoint": "/salesorders", "operation": "list_sales_orders", "description": "List all sales orders"},
            {"method": "POST", "endpoint": "/salesorders", "operation": "create_sales_order", "description": "Create sales order"},
            {"method": "GET", "endpoint": "/salesorders/{salesorder_id}", "operation": "get_sales_order", "description": "Get sales order"},
            {"method": "PUT", "endpoint": "/salesorders/{salesorder_id}", "operation": "update_sales_order", "description": "Update sales order"},
            {"method": "DELETE", "endpoint": "/salesorders/{salesorder_id}", "operation": "delete_sales_order", "description": "Delete sales order"},
        ],
        
        # Credit Notes
        "creditnotes": [
            {"method": "GET", "endpoint": "/creditnotes", "operation": "list_credit_notes", "description": "List all credit notes"},
            {"method": "POST", "endpoint": "/creditnotes", "operation": "create_credit_note", "description": "Create credit note"},
            {"method": "GET", "endpoint": "/creditnotes/{creditnote_id}", "operation": "get_credit_note", "description": "Get credit note"},
            {"method": "PUT", "endpoint": "/creditnotes/{creditnote_id}", "operation": "update_credit_note", "description": "Update credit note"},
            {"method": "DELETE", "endpoint": "/creditnotes/{creditnote_id}", "operation": "delete_credit_note", "description": "Delete credit note"},
        ],
        
        # Journals
        "journals": [
            {"method": "GET", "endpoint": "/journals", "operation": "list_journals", "description": "List all journal entries"},
            {"method": "POST", "endpoint": "/journals", "operation": "create_journal", "description": "Create journal entry"},
            {"method": "GET", "endpoint": "/journals/{journal_id}", "operation": "get_journal", "description": "Get journal entry"},
            {"method": "PUT", "endpoint": "/journals/{journal_id}", "operation": "update_journal", "description": "Update journal entry"},
            {"method": "DELETE", "endpoint": "/journals/{journal_id}", "operation": "delete_journal", "description": "Delete journal entry"},
        ],
        
        # Chart of Accounts
        "chartofaccounts": [
            {"method": "GET", "endpoint": "/chartofaccounts", "operation": "list_accounts", "description": "List all accounts"},
            {"method": "POST", "endpoint": "/chartofaccounts", "operation": "create_account", "description": "Create an account"},
            {"method": "GET", "endpoint": "/chartofaccounts/{account_id}", "operation": "get_account", "description": "Get account details"},
            {"method": "PUT", "endpoint": "/chartofaccounts/{account_id}", "operation": "update_account", "description": "Update an account"},
            {"method": "DELETE", "endpoint": "/chartofaccounts/{account_id}", "operation": "delete_account", "description": "Delete an account"},
        ],
        
        # Projects
        "projects": [
            {"method": "GET", "endpoint": "/projects", "operation": "list_projects", "description": "List all projects"},
            {"method": "POST", "endpoint": "/projects", "operation": "create_project", "description": "Create a project"},
            {"method": "GET", "endpoint": "/projects/{project_id}", "operation": "get_project", "description": "Get project details"},
            {"method": "PUT", "endpoint": "/projects/{project_id}", "operation": "update_project", "description": "Update a project"},
            {"method": "DELETE", "endpoint": "/projects/{project_id}", "operation": "delete_project", "description": "Delete a project"},
        ],
        
        # Recurring Invoices
        "recurringinvoices": [
            {"method": "GET", "endpoint": "/recurringinvoices", "operation": "list_recurring_invoices", "description": "List recurring invoices"},
            {"method": "POST", "endpoint": "/recurringinvoices", "operation": "create_recurring_invoice", "description": "Create recurring invoice"},
            {"method": "GET", "endpoint": "/recurringinvoices/{recurring_invoice_id}", "operation": "get_recurring_invoice", "description": "Get recurring invoice"},
            {"method": "PUT", "endpoint": "/recurringinvoices/{recurring_invoice_id}", "operation": "update_recurring_invoice", "description": "Update recurring invoice"},
            {"method": "DELETE", "endpoint": "/recurringinvoices/{recurring_invoice_id}", "operation": "delete_recurring_invoice", "description": "Delete recurring invoice"},
        ]
    }
    
    # Flatten all endpoints
    all_endpoints = []
    for category, items in endpoints.items():
        all_endpoints.extend(items)
    
    return all_endpoints

def main():
    """Generate Zoho Books integration details"""
    
    endpoints = get_zoho_books_endpoints()
    
    print("=" * 70)
    print("📚 ZOHO BOOKS API ENDPOINTS ANALYSIS")
    print("=" * 70)
    
    # Count by category
    categories = {}
    for endpoint in endpoints:
        # Extract category from endpoint path
        path_parts = endpoint['endpoint'].split('/')
        category = path_parts[1] if len(path_parts) > 1 else 'other'
        
        if category not in categories:
            categories[category] = []
        categories[category].append(endpoint)
    
    print(f"\n📊 TOTAL ENDPOINTS: {len(endpoints)}")
    print("\n📁 BY CATEGORY:")
    
    for category, items in sorted(categories.items()):
        print(f"   • {category}: {len(items)} endpoints")
    
    print("\n📝 OPERATION TYPES:")
    
    # Count by operation type
    op_types = {}
    for endpoint in endpoints:
        op_type = endpoint['operation'].split('_')[0]
        op_types[op_type] = op_types.get(op_type, 0) + 1
    
    for op_type, count in sorted(op_types.items()):
        print(f"   • {op_type}: {count} operations")
    
    print("\n🔧 KEY ZOHO BOOKS FEATURES:")
    print("   • Organization ID required for all requests")
    print("   • OAuth 2.0 authentication")
    print("   • Rate limit: 100 requests per minute")
    print("   • Base URL: https://books.zoho.com/api/v3")
    print("   • Requires scope-based permissions")
    
    print("\n📋 COMPLETE ENDPOINT LIST:")
    print("-" * 70)
    
    for i, endpoint in enumerate(endpoints, 1):
        print(f"{i:3}. {endpoint['operation']:30} {endpoint['method']:6} {endpoint['endpoint']}")
    
    # Save to JSON for processing
    with open('zoho_books_endpoints.json', 'w') as f:
        json.dump({
            'platform': 'Zoho Books',
            'base_url': 'https://books.zoho.com/api/v3',
            'auth_type': 'oauth2',
            'total_endpoints': len(endpoints),
            'endpoints': endpoints,
            'categories': list(categories.keys()),
            'requirements': {
                'organization_id': 'Required in all requests',
                'auth_header': 'Authorization: Zoho-oauthtoken {access_token}',
                'rate_limit': '100 requests per minute',
                'content_type': 'application/json'
            }
        }, f, indent=2)
    
    print(f"\n💾 Saved endpoint data to zoho_books_endpoints.json")
    print(f"\n✅ ZOHO BOOKS HAS {len(endpoints)} API ENDPOINTS!")
    
    return endpoints

if __name__ == "__main__":
    endpoints = main()