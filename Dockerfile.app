FROM node:16-alpine

WORKDIR /src/app

COPY src/app/package.json src/app/yarn.lock ./
RUN yarn install

COPY src/app .

EXPOSE 3000

ENV ENV_TYPE=staging

CMD ["yarn", "start"]