import boto3

rekognition = boto3.client('rekognition')

COLLECTION_ID = 'attendance-collection'

def lambda_handler(event, context):
    # Get uploaded image info
    bucket = event['Records'][0]['s3']['bucket']['name']
    photo = event['Records'][0]['s3']['object']['key']

    # Index the face into the collection
    response = rekognition.index_faces(
        CollectionId=COLLECTION_ID,
        Image={'S3Object': {'Bucket': bucket, 'Name': photo}},
        ExternalImageId=photo,  # Use filename as ID
        DetectionAttributes=['DEFAULT']
    )

    return {
        'statusCode': 200,
        'message': 'Face indexed successfully',
        'faceIds': [face['Face']['FaceId'] for face in response['FaceRecords']]
    }
