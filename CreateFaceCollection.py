import boto3

rekognition = boto3.client('rekognition')

def lambda_handler(event, context):
    collection_id = 'attendance-collection'

    try:
        response = rekognition.create_collection(
            CollectionId=collection_id
        )

        return {
            'statusCode': 200,
            'message': 'Collection created successfully',
            'collectionArn': response['CollectionArn']
        }

    except rekognition.exceptions.ResourceAlreadyExistsException:
        return {
            'statusCode': 400,
            'message': 'Collection already exists'
        }
