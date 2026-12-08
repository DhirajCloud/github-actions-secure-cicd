
const { test } = require('node:test');
const assert = require('node:assert/strict');

const { greet, addNumbers } = require('./app');

test('Greeting function works', () => {
    assert.equal(
        greet('DevOps'),
        'Hello, DevOps! Welcome to secure CI/CD.'
    );
});

test('Addition function works', () => {
    assert.equal(addNumbers(10, 20), 30);
});

test('Addition with zero works', () => {
    assert.equal(addNumbers(5, 0), 5);
});
