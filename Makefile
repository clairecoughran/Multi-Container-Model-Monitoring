# Names used throughout the Makefile
NETWORK=sentiment-network
VOLUME=prediction-logs

API_IMAGE=fastapi-image
DASH_IMAGE=dashboard-image

API_CONTAINER=fastapi-container
DASH_CONTAINER=dashboard-container


build:
	docker build -t $(API_IMAGE) ./api     
	docker build -t $(DASH_IMAGE) ./monitoring

run:
	docker network create $(NETWORK) 
	docker volume create $(VOLUME) 
	docker run -d --name $(API_CONTAINER) --network $(NETWORK) -p 8000:8000 -v $(VOLUME):/api/logs $(API_IMAGE)
	docker run -d --name $(DASH_CONTAINER) --network $(NETWORK) -p 8501:8501 -v $(VOLUME):/monitoring/logs $(DASH_IMAGE)


clean:
	docker stop $(API_CONTAINER) $(DASH_CONTAINER)
	docker rm $(API_CONTAINER) $(DASH_CONTAINER)

	docker network rm $(NETWORK)
	docker volume rm $(VOLUME)