import helpers
import evexso
from datetime import datetime


helpers.load_settings('VYN')
helpers.session['user'] = {}
helpers.session['user']['user_id']  = 'subhrajit'
helpers.session['activity_id']      = 'jw'
helpers.session['session_id']       = 'wibble'
helpers.session['platform']         = 'test'
helpers.session['logging_key']      = 'div'
helpers.running_local   = True

def addAttributes(myob_so, record):
    try:
        
        sql_command_pick_instructions = """
        SELECT instructions_pick
        FROM sales_order
        WHERE sales_order = '{}'
        """.format(record['outgoing_consignment_id'])
        picker_instructions = evexso.query_staging(sql_command_pick_instructions)['results']
        if "ShipToContact" in myob_so:
            record['ShipToContact'] = myob_so['ShipToContact']
        else:
            record['ShipToContact'] = {}
            record['ShipToContact']['Attention'] = ''
        if "BillToAddress" in myob_so:
            if myob_so['BillToAddress'] != None:
                record['BillToAddress'] = myob_so['BillToAddress']
        if "ShipToAddress" in myob_so:
            if myob_so['ShipToAddress'] != None:
                record['ShipToAddress'] = myob_so['ShipToAddress']
        record['picker_instructions'] = picker_instructions[0]['instructions_pick']
        record['MYOB_SO'] = myob_so['OrderNbr']
        record['Project'] = myob_so['Project']
    except Exception as e:
        t = {}
        t['error'] = 'Error in addAttributes: {}'.format(e)

record = {
                    "outgoing_consignment_id": "340339",
                    "consignment_number": "FWD59282462",
                    "storage": "",
                    "courier_id": "VYN",
                    "courier_service": "DAILYFREIGHT",
                    "courier_sort_code": None,
                    "date_despatch": "28/10/2025",
                    "warehouse": "CHC",
                    "our_reference": "340339",
                    "entity": "sales_order",
                    "entity_key": "340339",
                    "entity_reference": "8553689",
                    "entity_name": "Radcliffe Electrical (Westport)",
                    "invoice_number": None,
                    "supply_location_id": "SL-00002502",
                    "address_1": "10D Lyndhurst Street",
                    "address_2": "Westport",
                    "suburb": "Buller",
                    "state": "",
                    "postcode": "7825",
                    "country": "NZ",
                    "contact_name": "Radcliffe Electrical (Westport)",
                    "contact_phone": "+64 3 789 6300",
                    "contact_email": "westport@radcliffe.co.nz",
                    "payment_amount": 0,
                    "status": "complete",
                    "complete": True,
                    "outgoing_manifest_id": "MF-00002818",
                    "delivery_sequence": 0,
                    "timestamp_completed": "2025-10-28T00:29:19.980164",
                    "tracking_status": "Delivered",
                    "timestamp_created": "2025-10-28T00:27:24.569222",
                    "timestamp_manifested": "2025-10-28T00:29:19.882556",
                    "location_type": None,
                    "location_key": None,
                    "user_created": "mclachlana",
                    "user_manifested": "mclachlana",
                    "charge_type": "sender",
                    "charge_account": "",
                    "cost_centre": None,
                    "special_instructions": "",
                    "latitude": 0,
                    "longitude": 0,
                    "address_id": "",
                    "authority_to_leave": False,
                    "dangerous_goods": False,
                    "placard_load": False,
                    "estimated_cost_total": 0,
                    "estimated_cost_base": 0,
                    "estimated_cost_tax": 0,
                    "estimated_cost_fuel": 0,
                    "estimated_delivery_date": None,
                    "timestamp_delivered": "2025-10-28T00:29:19.980164",
                    "weight_kg": 100,
                    "volume_m3": 0.624,
                    "pallets_chep": 0,
                    "pallets_loscam": 0,
                    "pallets_other": 0,
                    "skids": 0,
                    "cartons": 0,
                    "package_count": 1,
                    "form_entry_id": "",
                    "external_status": "Completed",
                    "external_complete": True,
                    "delivery_docket_printed": True,
                    "invoice_printed": False,
                    "consignment_labels_printed": False,
                    "consignment_label_url": "",
                    "consignment_label_base64": "",
                    "consignment_label_zpl": "",
                    "consignment_tracking_url": "",
                    "consignment_tracking_id": "",
                    "api_response": "",
                    "payment_received": 0,
                    "estimated_weight_kg": 0,
                    "estimated_volume_m3": 0,
                    "despatch_status": "",
                    "erp_custom_update": False,
                    "loading_status": None,
                    "sales_rep": "PIEPLE",
                    "customer_order": "8553689",
                    "business_unit": "CHC",
                    "customer_code": "R2360",
                    "display_name": "Radcliffe Electrical (Westport)",
                    "edi_store_code": "",
                    "edi_department_code": "",
                    "edi_region": "",
                    "edi_for_store_code": "",
                    "edi_to_department_code": "",
                    "edi_entity_reference": "",
                    "courier_name": "Vynco",
                    "courier_service_name": "Daily Freight",
                    "despatch_method": "pickup",
                    "can_be_consigned": True,
                    "form_delivery": "",
                    "capture_consignment_number": True,
                    "capture_cost": False,
                    "require_weight": False,
                    "activity_deliver": False,
                    "require_dimensions": False,
                    "address_valid": True,
                    "packages_valid": True,
                    "lines": [
                        {
                            "outgoing_consignment_id": "340339",
                            "outgoing_consignment_line": 1,
                            "description": "A/M FAN KIT AX 150 6m BND FIX",
                            "document_type": "pick",
                            "document_key": "2025-10-27-19-42-00-779712-8d6b6798-b785-4240-90e4-5e5c82bfa365",
                            "document_line": 1,
                            "inventory_code": "VBG4K6",
                            "serial_batch": "",
                            "quantity": 10,
                            "unit_cost": 0,
                            "weight_kg": 0,
                            "pick_document_type": "sales_order",
                            "pick_document_key": "340339",
                            "pick_document_line": 1,
                            "type": "Shipment",
                            "edi_store_code": "",
                            "edi_department_code": "",
                            "edi_region": "",
                            "edi_for_store_code": "",
                            "edi_to_department_code": "",
                            "edi_entity_reference": "",
                            "sales_order_line_type": "inventory",
                            "sales_order_line_recipe": "",
                            "sales_order_line_quantity_uom": 10,
                            "sales_order_line_unit_of_measure": "EA",
                            "display_code": "VBG4K6",
                            "date_code": "",
                            "un_code": None,
                            "dg_class": None,
                            "sub_risk": None,
                            "packaging_group": None,
                            "proper_shipping_name": None,
                            "package_type": None,
                            "weight_volume_uom": None,
                            "weight_volume_value": None,
                            "marine_pollutant": None,
                            "temperature_controlled": None,
                            "empty_dg_container": None,
                            "form_entries": [],
                            "backordered": 0
                        }
                    ],
                    "dangerous_goods_information": [],
                    "packages": [
                        {
                            "outgoing_consignment_id": "340339",
                            "package_reference": "EVXO00043923",
                            "package_barcode": "100000000000383308",
                            "package_barcode_text": "",
                            "type": "81",
                            "contents_description": "Mixed Contents",
                            "storage": "",
                            "package_type": None,
                            "quantity": 1,
                            "unit_of_measure": None,
                            "height_cm": 65,
                            "width_cm": 80,
                            "depth_cm": 120,
                            "weight_kg": 100,
                            "loaded": True,
                            "delivered": True,
                            "package_barcode_zpl": "",
                            "package_barcode_base64": "",
                            "timestamp_delivered": "2025-10-28T00:29:19.980164",
                            "pack_type_description": "PALLET - EURO",
                            "pallet_type": "",
                            "courier_type": "",
                            "override_courier_id": "",
                            "override_courier_service": "",
                            "physical_location_key": "",
                            "edi_store_code": "",
                            "edi_department_code": "",
                            "edi_region": "",
                            "edi_for_store_code": "",
                            "edi_to_department_code": "",
                            "edi_entity_reference": "",
                            "pack_closed_time": "2025-10-28T00:27:22.395752",
                            "contents": []
                        }
                    ],
                    "delivery_manifest_location": {},
                    "pod": {},
                    "pod_timestamp": "",
                    "pod_user_id": "",
                    "pod_user_name": "",
                    "user_id": "subhrajit",
                    "user_name": "Subhrajit",
                    "ShipToContact": {
                        "id": "29fc0aec-5951-4df2-a39e-b1e08ee3db14",
                        "rowNumber": 1,
                        "note": None,
                        "Attention": "",
                        "BusinessName": "Radcliffe Electrical (Westport)",
                        "Email": "westport@radcliffe.co.nz",
                        "Phone1": "+64 3 789 6300",
                        "custom": ""
                    },
                    "BillToAddress": {
                        "id": "8ffe5175-46ec-4d6a-8313-12cbf436b623",
                        "rowNumber": 1,
                        "note": None,
                        "AddressLine1": "Private Bag 92641",
                        "AddressLine2": "Symonds Street",
                        "City": "Auckland",
                        "Country": "NZ",
                        "PostalCode": "1150",
                        "State": "",
                        "custom": ""
                    },
                    "ShipToAddress": {
                        "id": "8ffe5175-46ec-4d6a-8313-12cbf436b623",
                        "rowNumber": 1,
                        "note": None,
                        "AddressLine1": "10D Lyndhurst Street",
                        "AddressLine2": "Westport",
                        "City": "Buller",
                        "Country": "NZ",
                        "PostalCode": "7825",
                        "State": "",
                        "custom": ""
                    },
                    "picker_instructions": "OrderType:Order - RefNumber: -",
                    "MYOB_SO": "124444",
                    "Project": "X"
                }
t = {}
t['record'] = record

run_new_process = True
    
### OK, we need to get the document from the ERP so we can add backorder lines AND ensure we have the correct pricing etc
pl = {}
pl['entity'] = 'erp'
pl['action'] = 'call'
d = {}
d['entity'] = 'sales_order'
d['action'] = 'get_one'
d['data'] = {}
d['data']['sales_order'] = record['entity_key']

pl['data'] = d
### Lets get the record
res = helpers.lambda_call(params=pl)['results']['results']

t = {}
t['res']                = res
#t['res_details']        = res[0]['Details']
#t['res_orders_details'] = res[0]['Orders'][0]['Details']
### Set the backordered to zero
for l in record['lines']:
    l['backordered'] = 0.0

if run_new_process:
    
    sql_command = """
    SELECT sales_order,
           sales_order_line, 
           entity_key, 
           description, 
           erp_line_number, 
           type, 
           quantity_ordered, 
           quantity_supplied
    FROM  sales_order_line 
    WHERE sales_order = '{}'
    AND   type = 'kit'
    ORDER BY erp_line_number, type
    """.format(record['outgoing_consignment_id'])
    kits = evexso.query_staging(sql_command)['results']
    t = {}
    for k in kits:
        sql_command = """
        SELECT sales_order_line, 
               entity_key, 
               description, 
               erp_line_number, 
               type, 
               quantity_ordered, 
               quantity_supplied
               
        FROM  sales_order_line 
        WHERE sales_order = '{sales_order}'
        AND   erp_line_number = '{erp_line_number}
        AND   type = 'kitLine'
        ORDER BY sales_order_line
        """.format(**k)
        kit_lines = evexso.query_staging(sql_command)['results']

        supplied_in_full = True
        for kl in kit_lines:
            if kl['quantity_supplied'] != kl['quantity_ordered']:
                supplied_in_full = False
        
        if supplied_in_full:
            sol = {}
            sol['inventory_code']     = k['entity_key']
            sol['display_code']       = k['entity_key']
            sol['description']        = k['description']
            sol['quantity']           = k['quantity_ordered']
            sol['sales_order_line_type'] = 'kit'
            sol['backordered']        = 0.0

            record['lines'].append(sol)
    myob_so = {}
    try:
        warehouse = record['warehouse']
        order = res[0]
        myob_so = order['Orders'][0]
        t = {}
        
        t = {}
        t['results'] = []
        for line_detail in myob_so['Details']:
            if warehouse == line_detail['WarehouseID']:
                t['results'].append(line_detail)
                found = False
                on_pick = False
                is_a_kit = False
                if line_detail['OpenQty'] == 0:
                    found = True
                    for k in kits:
                        if k['entity_key'].strip() == line_detail['InventoryID'].strip():
                            found = False
                            is_a_kit = True
                            break
                    if found:
                        continue
                
                t['action'] = 'Process Line'
                t['data'] = line_detail
                t['order_line'] = {}
                t['is_a_kit']   = is_a_kit
                for sl in order['Details']:
                    if sl['OrderLineNbr'] == line_detail['LineNbr']:
                        if not is_a_kit:
                            found = True
                            t['order_line'] = sl
                            
                            for el in record['lines']:
                                if el['pick_document_line'] == sl['LineNbr']:
                                    on_pick = True
                                    if order['Status'] == 'Open':
                                        el['backordered'] = line_detail['OpenQty'] - el['quantity']
                                    else:
                                        el['backordered'] = line_detail['OpenQty']
                                    #el['price_unit'] = round(l['DiscountedUnitPrice'],2)
                                    #el['price_extended'] = round(el['price_unit'] * el['quantity_supplied'],2)
                                    if el['backordered'] < 0:
                                        el['backordered'] = 0
                        else:
                            qty = sl['ShippedQty']
                            
                        break
                        
                if not found or not on_pick:
                    
                    #if l['OpenQty'] > 0:
                    sol = {}
                    sol['document_line']     = line_detail['LineNbr']
                    sol['pick_document_line'] = line_detail['LineNbr']
                    sol['inventory_code']     = line_detail['InventoryID']
                    sol['display_code']       = line_detail['InventoryID']
                    sol['description']        = line_detail['LineDescription']
                    sol['sales_order_line_unit_of_measure'] = line_detail['UOM']
                    sol['quantity'] = 0
                    #sol['pick_document_line'] = line_detail['LineNbr'] #added by divya
                    #sol['pick_document_line']  = sl['OrderLineNbr']
                    if is_a_kit:
                        sol['quantity'] = qty
                        
                    ## Below 4 lines Hashed by JB @ 11:46am on 11/7/2024:
                    #if not on_pick:
                    #     sol['quantity']       = l['QtyOnShipments']
                    #else:
                    #    sol['quantity']           = 0
                    sol['backordered']        = line_detail['OpenQty']
                    #sol['price_unit']         = round(l['DiscountedUnitPrice'],2)
                    #sol['price_extended']     = 0
                    try:
                        if (sol['quantity'] > 0 or sol['backordered'] > 0) and not is_a_kit:
                            record['lines'].append(sol)
                    except:
                        if sol['quantity'] == '':
                            record['lines'].append(sol)
                    
                    t['IGNORED'] = True
                    t['sol'] = sol
        
        record['date_despatch'] = datetime.strptime(record['date_despatch'], '%Y-%m-%d').strftime('%d/%m/%Y')    
            
    except Exception as e:
        t = {}
        t['error processing lines'] = '{}',format(e)
    
    addAttributes(myob_so, record)
    try:
        record['lines'] = sorted(record['lines'], key=lambda x: (x['pick_document_line']))
        print(record['lines'])
    except Exception as e:
        t = {}
        t['error_sorting'] = 'Error in sorting: {}'.format(e)




else:
    sql_command = """
    SELECT sales_order_line, 
           entity_key, 
           description, 
           erp_line_number, 
           type, 
           quantity_ordered, 
           quantity_supplied
    FROM  sales_order_line 
    WHERE sales_order = '{}'
    AND   type = 'kit'
    ORDER BY erp_line_number, type
    """.format(record['outgoing_consignment_id'])
    kits = evexso.query_staging(sql_command)['results']
    
    try:
        order = res[0]
        myob_so = order['Orders'][0]
           
        for line_detail in myob_so['Details']:
            found = False
            on_pick = False
            is_a_kit = False
            if line_detail['OpenQty'] == 0:
                found = True
                for k in kits:
                    if k['entity_key'].strip() == line_detail['InventoryID'].strip():
                        found = False
                        is_a_kit = True
                        break
                if found:
                    continue
            t = {} 
            t['action'] = 'Process Line'
            t['data'] = line_detail
            t['order_line'] = {}
            t['is_a_kit']   = is_a_kit
            for sl in order['Details']:
                if sl['OrderLineNbr'] == line_detail['LineNbr']:
                    if not is_a_kit:
                        found = True
                        t['order_line'] = sl
                        
                        for el in record['lines']:
                            if el['pick_document_line'] == sl['LineNbr']:
                                on_pick = True
                                if order['Status'] == 'Open':
                                    el['backordered'] = line_detail['OpenQty'] - el['quantity']
                                else:
                                    el['backordered'] = line_detail['OpenQty']
                                #el['price_unit'] = round(l['DiscountedUnitPrice'],2)
                                #el['price_extended'] = round(el['price_unit'] * el['quantity_supplied'],2)
                                if el['backordered'] < 0:
                                    el['backordered'] = 0
                    else:
                        qty = sl['ShippedQty']
                        
                    break
                    
            if not found or not on_pick:
                t['result'] = 'Not Found'
                #if l['OpenQty'] > 0:
                sol = {}
                sol['inventory_code']     = line_detail['InventoryID']
                sol['display_code']       = line_detail['InventoryID']
                sol['description']        = line_detail['LineDescription']
                sol['quantity'] = 0
                #sol['pick_document_line'] = line_detail['LineNbr'] #added by divya
                #sol['pick_document_line']  = sl['OrderLineNbr']
                if is_a_kit:
                    sol['quantity'] = qty
                    
                ## Below 4 lines Hashed by JB @ 11:46am on 11/7/2024:
                #if not on_pick:
                #     sol['quantity']       = l['QtyOnShipments']
                #else:
                #    sol['quantity']           = 0
                sol['backordered']        = line_detail['OpenQty']
                #sol['price_unit']         = round(l['DiscountedUnitPrice'],2)
                #sol['price_extended']     = 0
                try:
                    if (sol['quantity'] > 0 or sol['backordered'] > 0):
                        record['lines'].append(sol)
                except:
                    if sol['quantity'] == '':
                        record['lines'].append(sol)
                
                t['IGNORED'] = True
                t['sol'] = sol
            t['results'] = record['lines']
    except Exception as e:
        t = {}
        t['error processing lines']                = '{}',format(e)