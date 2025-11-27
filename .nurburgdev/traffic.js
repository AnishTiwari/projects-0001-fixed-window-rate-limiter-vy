import http from 'k6/http';
import { check, sleep } from 'k6';
import { Rate } from 'k6/metrics';

export let errorRate = new Rate('errors');

export let options = {
  vus: 10,
  duration: '2m',
};

const BASE_URL = 'http://dummy-email-server:8000';

export default function () {
  const params = {
    headers: {
      'Content-Type': 'application/json',
    },
  };

  let response1 = http.post(
    `${BASE_URL}/email`, 
    JSON.stringify({
      "sender_email": "anunay@nurburg.dev",
      "email_count": 1000,
      "ip_address": "10.10.10.10"
    }), 
    params,
  );
  
  
  check(response1, {
    'POST /email status is 200': (r) => r.status === 200,
  }) || errorRate.add(1);
  sleep(1);
}
