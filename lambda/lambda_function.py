import json
import boto3
from datetime import datetime
from decimal import Decimal

# Initialize DynamoDB
dynamodb = boto3.resource('dynamodb')
table_name = 'LoadSheddingCache'

def lambda_handler(event, context):
    """
    Main Lambda handler function
    Handles GET requests to fetch load shedding status
    """
    
    try:
        # Get area from query parameters
        if 'queryStringParameters' not in event or event['queryStringParameters'] is None:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Missing required parameter: area',
                    'usage': 'GET /?area=cape-town'
                })
            }
        
        area = event['queryStringParameters'].get('area', '').lower()
        
        if not area:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Area parameter cannot be empty',
                    'usage': 'GET /?area=cape-town'
                })
            }
        
        # Try to get from cache first
        table = dynamodb.Table(table_name)
        
        try:
            response = table.get_item(Key={'area': area})
            
            if 'Item' in response:
                # Check if cache is still fresh (less than 5 minutes old)
                cached_time = datetime.fromisoformat(response['Item']['timestamp'])
                current_time = datetime.now()
                time_diff = (current_time - cached_time).total_seconds()
                
                if time_diff < 300:  # 5 minutes = 300 seconds
                    # Return cached data
                    return {
                        'statusCode': 200,
                        'headers': {
                            'Content-Type': 'application/json',
                            'Access-Control-Allow-Origin': '*'
                        },
                        'body': json.dumps({
                            'area': response['Item']['area'],
                            'stage': int(response['Item']['stage']),
                            'status': response['Item']['status'],
                            'last_updated': response['Item']['timestamp'],
                            'source': 'cache',
                            'cache_age_seconds': int(time_diff)
                        })
                    }
        except Exception as e:
            print(f"Cache read error: {str(e)}")
        
        # Fetch fresh data (simulated)
        stage = get_simulated_stage(area)
        status = get_status_message(stage)
        
        # Cache the result
        try:
            table.put_item(
                Item={
                    'area': area,
                    'stage': Decimal(str(stage)),
                    'status': status,
                    'timestamp': datetime.now().isoformat()
                }
            )
        except Exception as e:
            print(f"Cache write error: {str(e)}")
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'area': area,
                'stage': stage,
                'status': status,
                'last_updated': datetime.now().isoformat(),
                'source': 'live'
            })
        }
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'error': 'Internal server error',
                'message': str(e)
            })
        }

def get_simulated_stage(area):
    """
    Simulate load shedding stage based on area
    """
    area_stages = {
        'cape-town': 2,
        'johannesburg': 3,
        'durban': 1,
        'pretoria': 2,
        'port-elizabeth': 0,
        'bloemfontein': 1,
        'east-london': 2
    }
    return area_stages.get(area, 0)

def get_status_message(stage):
    """
    Convert stage number to human-readable message
    """
    messages = {
        0: 'No load shedding',
        1: 'Stage 1 - Minimal disruption',
        2: 'Stage 2 - Moderate disruption',
        3: 'Stage 3 - Significant disruption',
        4: 'Stage 4 - Severe disruption',
        5: 'Stage 5 - Critical disruption',
        6: 'Stage 6 - Extreme disruption'
    }
    return messages.get(stage, 'Unknown status')


